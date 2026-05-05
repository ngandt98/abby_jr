---
name: check-guide-vs-app
description: Compare a help.airreviews.io user guide page against the live AG Product Reviews (Air Reviews) app to find outdated, missing, renamed, or removed content. Triggers when the user sends a `https://help.airreviews.io/...` URL with intent like "check outdate", "có outdate không", "so sánh với app", "compare guide vs app", or just pastes a guide link with a short verb. Produces a structured diff report and (optionally) a draft replacement page in `drafts/<slug>.md` matching the existing GitBook markdown style.
---

# check-guide-vs-app

Audit one user-guide page against the actual app UI. Input is a guide URL. Output is a structured diff (and optionally a rewritten draft).

## When to use

Trigger this skill when the user:
- Pastes a `help.airreviews.io/...` URL and asks whether it's outdated, or asks to compare it to the app.
- Says "check user guide", "check outdate", "check page X", "so sánh", etc., referencing a guide URL.
- Asks for a draft to replace an outdated guide page (often as a follow-up — rerun this skill or extend the same run).

Do NOT trigger for: general guide questions without a specific page, GitBook structure/sitemap questions, or for requests that are purely about screenshots (use `guide-screenshot` instead).

## Inputs

- **Guide URL** (required) — e.g. `https://help.airreviews.io/display-reviews/review-carousel`.
- **Optional flags from user phrasing**:
  - "draft" / "tạo draft" → also write `drafts/<slug>.md` after the diff.
  - "no preview/booster" / "không cần preview" → omit the right-sidebar Preview / Review booster sections from the draft.
  - "raw report" → skip the draft, return diff only.

If the URL is missing, ask once.

## Workflow

### Step 0 — Pre-flight

- Read `MEMORY.md` references for the project (Shopify store, app paths, Playwright setup) only if not already in context. Don't re-read on every run.
- Make sure only one Playwright MCP instance is active. If `browser_navigate` returns `Browser is already in use for /Users/avada/Library/Caches/ms-playwright/mcp-chrome-...`, kill the older `npm exec @playwright/mcp@latest` PID via `ps aux | grep playwright | grep -v grep` + `kill <pid>` and retry. Do NOT use `--isolated` (would lose the saved Shopify session).

### Step 1 — Fetch guide content

```
WebFetch(url=<guide URL>, prompt="Extract ALL content from this page: every heading, every described setting/field with its exact label, every step in any procedure, every UI element name in bold/quotes, screenshot captions, navigation paths mentioned, and any 'Last updated' date. Preserve order. Output as a structured outline.")
```

Note the guide's stated **navigation path** ("go to X → Y → Setup") — this is the cheapest hint for finding the matching app screen.

### Step 2 — Map guide URL → app admin URL

Air Reviews admin base: `https://admin.shopify.com/store/abby-florist-store/apps/air-reviews-1/embed`

Top-level app sections (current, post-restructure):

| Guide URL prefix | App admin path |
|---|---|
| `/manage-reviews/...` | `/embed/reviews/list` (and child routes) |
| `/collect-reviews/...` | `/embed/collect-reviews` |
| `/branding/...` | `/embed/branding` |
| `/display-reviews/<feature>` | `/embed/display-settings` then click the feature's **Setup** card |
| `/analytics/...` | `/embed/analytics` |
| `/settings/...` | `/embed/settings` |
| `/integrations/...` | usually under `/embed/settings` or `/embed/partners` — check both |

For `/display-reviews/<feature>`, the in-app sub-route is typically `/embed/display-settings/<feature>` (e.g. `submit-form`, `review-carousel`, `review-box`, `star-rating`, `review-popup`, `review-sidebar`, `testimonials`, `instagram-feed`, `upsell-product-review`, `all-reviews-page`). If a direct sub-route 404s or shows the parent, fall back to navigating `/embed/display-settings` and clicking the matching **Setup** card.

If the URL shape doesn't match the table, navigate to `/embed` and use the in-app navigation panel (cards on the homepage or left-rail items) to find the matching screen.

### Step 3 — Capture app state

```
mcp__playwright__browser_navigate    → app admin URL
mcp__playwright__browser_wait_for    → time: 3   (let iframe load; app is iframed in Shopify admin)
mcp__playwright__browser_snapshot    → returns refs prefixed with `f` (inside iframe)
```

If the page snapshot is mostly empty (iframe still loading), wait again and re-snapshot.

**Expand collapsed sections.** Many app screens have collapsible groups (e.g. **Advanced settings**, **Review booster**) that hide settings not visible on first paint. Click each collapse toggle and re-snapshot, or evaluate JS to read the inner HTML directly:

```js
(el) => el.parentElement.outerHTML.substring(0, 6000)
```

Common gotchas:
- `browser_click` may silently no-op when iframe content is still painting — verify by re-snapshotting and checking that the chevron icon ref changed. Re-click if needed, but watch for double-toggle.
- `browser_evaluate` with raw DOM queries fails on the iframe (cross-origin). Always pass a `target` ref so the eval runs scoped inside the iframe.
- The right-sidebar **Preview** panel and **Review booster** card appear on many Display-reviews sub-screens — capture them only if relevant; the user often wants them excluded from the draft.

### Step 4 — Build the diff

Walk through both inventories and produce four buckets. Use the **exact UI labels** from each side — case and pluralization matter (e.g. guide "Validation Text Color" vs app "Validations text color").

1. **Matches** — items present and named the same in both. Keep this short; one bullet per group.
2. **Outdated / removed** — fields, sections, buttons in the guide that no longer exist in the app. Flag explicitly so the user knows what to delete.
3. **Renamed** — same concept, different label. Show "guide → app".
4. **New in app, missing from guide** — features/fields/sections present in the app but not documented. This is usually the largest bucket and the highest-value finding.

Also note **structural changes** outside those buckets:
- Navigation path differences ("guide says X → Y, app actually X → Z → Setup").
- Save behavior changes (auto-save vs explicit Save button).
- Page split/merge (e.g. one feature now has its own subpage with a "Read guide" link from the app).

### Step 5 — Report

Write the report directly in chat (Vietnamese unless user clearly switched to English). Recommended structure:

```
## So sánh

### Khớp với app
- ...

### Outdated / không còn
- **Field name** — explanation
- ...

### Đổi tên
- "Guide label" → "App label"

### Mới trong app, guide chưa có
- **Feature/field** — what it does
- ...

### Thay đổi cấu trúc
- ...

## Kết luận
<one paragraph: how outdated, recommend rewrite vs patch>
```

Don't include screenshots in the report — that's a separate task (use `guide-screenshot` if asked).

### Step 6 (optional) — Draft replacement

If the user asked for a draft, write `drafts/<slug>.md`. Match the GitBook markdown style of existing drafts (`drafts/review-box.md`, `drafts/manage-reviews-final.md`, `drafts/branding.md`, `drafts/quick-start.md`).

Style rules from existing drafts:
- YAML frontmatter with `description: >-` (multi-line, one paragraph).
- `# Page title` (H1, sentence case matching the app heading).
- Top-level sections `## **1. Title**` / `## **2. Title**` (numbered, **bold inside** the heading).
- Sub-sections `### **2.1 Title**` / `### **2.2 Title**`.
- Bullet lists for fields: `* **Field name** — what it controls`.
- Use `[//]: # (Screenshot TODO: <description>)` placeholders where screenshots are needed — leave them for the user to fill via `guide-screenshot` later.
- For features that have their own subpage (e.g. **Suggest keywords**, **Dynamic question**), add a one-paragraph teaser and a `> See the full guide: [Title](https://help.airreviews.io/...)` link rather than duplicating content.
- End with a `***` divider and an italic outcome sentence (see `review-box.md` ending).
- Skip the `## Review booster` and `## Preview` sections by default unless the user asks for them.

Slug rule: take the last path segment of the guide URL (`/display-reviews/review-carousel` → `review-carousel.md`).

After writing, mention the file path back so the user can copy into GitBook.

## Output discipline

- Don't restate the workflow in the response — just deliver the diff and the conclusion.
- Don't mass-screenshot during the audit. The audit is text/snapshot based.
- Don't edit the live guide via the GitBook API in this skill — drafts go to local `drafts/` only. Publishing is a separate, explicit user action.
- Never echo the GitBook token from `.env`.

## When to deviate

- User pastes a URL outside `help.airreviews.io` (e.g. an Avada blog post) → ask whether they want the same audit or just a content review.
- The matching app screen is gated behind a paywall / requires a feature flag → say so and stop; don't guess.
- The guide page is a parent index (no settings of its own, just child links) → list which child pages exist in the app vs. the guide and stop there; don't try to diff field-by-field.
