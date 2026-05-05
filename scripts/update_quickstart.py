#!/usr/bin/env python3
"""Create a draft change request on GitBook to update the Air Reviews Quick Start page.

Behaviour:
- New draft content goes at the TOP.
- Old content kept below under a clearly-marked "DELETE AFTER REVIEW" section.
- Change request is created in DRAFT state — never merged automatically.
- Only operates on the Air Reviews Help Center space configured in .env.
"""
import json
import os
import sys
import urllib.request
import urllib.error

TOKEN = os.environ["GITBOOK_TOKEN"]
SPACE_ID = os.environ["GITBOOK_SPACE_ID"]

ALLOWED_SPACE = "VvJ89NUauGqmhX7UzkgE"  # Air Reviews Help Center
if SPACE_ID != ALLOWED_SPACE:
    sys.exit(f"Refusing to run: SPACE_ID={SPACE_ID} is not the allowed Air Reviews space.")

PAGE_ID = "FtxLy1SSv2oxn1hd3PBa"  # Quick start
API = "https://api.gitbook.com/v1"

def api(method, path, body=None):
    url = f"{API}{path}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {TOKEN}")
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} on {method} {path}", file=sys.stderr)
        print(e.read().decode(), file=sys.stderr)
        raise

# 1. Fetch current page markdown
current = api("GET", f"/spaces/{SPACE_ID}/content/page/{PAGE_ID}?format=markdown")
old_md = current["markdown"]

# 2. Build new combined markdown
new_draft = """---
description: >-
  Quickstart lists the very first actions merchants can take to get Air Reviews
  running on their store.
---

# Quick start

The Air Reviews **homepage** is your central hub. From here you can monitor review performance, run the 2-step Quickstart, get help, and discover related apps.

> 📸 *Screenshot placeholder — homepage overview (full page)*

### At a glance

The metrics row at the top of the homepage gives you a snapshot of your review program:

* **Latest reviews** — the most recent reviews customers have submitted
* **Conversion rate** — % of review requests that turned into a published review, with quick links to *Requests sent* and *Reviews collected*
* **Unrequested Orders** — orders that haven't been asked for a review yet, plus *Failed requests* and *Waiting requests*

{% hint style="info" %}
Click any number to jump straight into the matching list under **Collect reviews**.
{% endhint %}

### Quickstart (2 steps)

The Quickstart card walks you through the minimum setup to start showing reviews on your store.

#### Step 1 — Enable app

Click **Activate app** on the Quickstart card. This automatically turns on the Air Reviews app embed in your active theme — no need to open the theme editor manually.

After it runs, click **Refresh status** to confirm.

> 📸 *Screenshot placeholder — Quickstart Step 1 expanded with Activate app button*

#### Step 2 — Add review box widget

The review box is the main widget that displays reviews on your product pages.

Click **Add review box** on the Quickstart card. You'll be taken straight to your theme editor with the review box block pre-loaded — choose where you want it on the product page and click **Save**.

> 📸 *Screenshot placeholder — Quickstart Step 2 expanded with Add review box button*

For more layout / styling options, see [Review box](../display-reviews/review-box.md).

### What to do next

Once the 2-step Quickstart is done, common next steps are:

* **Collect more reviews** — set up automatic [Review request](../collect-reviews/review-request.md) emails, or [import existing reviews](../collect-reviews/import-reviews-by-url.md) from AliExpress, Amazon, .XLSX, etc.
* **Customise the look** — adjust colors and typography in [Branding](../display-reviews/branding.md)
* **Add more widgets** — [Star rating](../display-reviews/star-rating.md), [Review carousel](../display-reviews/review-carousel.md), [All reviews page](../display-reviews/all-reviews-page.md), and more
* **Track performance** — open the [Analytics](../manage-reviews/analytics.md) page

### Get help

* **Chat with us** — in-app live chat from the Helpdesk card on homepage
* **Read guide** — opens this help center
* **What's new** — click the *What's new* button at the top of the homepage to see the latest features (currently 46 updates available)
* **Change language** — use the *App language* selector at the top right to switch the admin UI language

{% hint style="info" %}
Can't find what you're looking for? Reach out to our Customer Success team via in-app live chat, or browse our [FAQs](../faqs.md).
{% endhint %}

---

## 🗑️ OLD VERSION — preserved for reference, please DELETE this entire section after review

"""

# Strip the original frontmatter from the old markdown so we don't have two top-level docs
old_body = old_md
if old_body.startswith("---"):
    parts = old_body.split("---", 2)
    if len(parts) >= 3:
        old_body = parts[2].lstrip("\n")

combined = new_draft + old_body

# 3. Create a change request
print("Creating change request...")
cr = api("POST", f"/spaces/{SPACE_ID}/change-requests", {
    "subject": "Refresh Quick Start page to match current app UI (homepage redesign + 2-step Quickstart)",
    "description": "Drafted by Claude. New version on top, old version preserved at bottom for side-by-side comparison. Screenshots are placeholders — will be replaced after structural review."
})
cr_id = cr["id"]
cr_url = cr.get("urls", {}).get("app") or f"https://app.gitbook.com/s/{SPACE_ID}/~/changes/{cr_id}"
print(f"  CR id: {cr_id}")
print(f"  CR url: {cr_url}")

# 4. Write the new content into the change request
print("Writing combined markdown into the change request...")
result = api("PUT", f"/spaces/{SPACE_ID}/change-requests/{cr_id}/content/page/{PAGE_ID}", {
    "markdown": combined
})
print("  Done.")
print()
print("Open this URL to review (do NOT merge until happy):")
print(f"  {cr_url}")
