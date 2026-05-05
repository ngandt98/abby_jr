# Manage Reviews — guide update draft

Source page (current): https://help.airreviews.io/manage-reviews/manage-reviews
App URL inspected: `/embed/reviews/list` (AG Product Reviews, store `abby-florist-store`)
Captured: 2026-05-05

---

## A. Current app UI (source of truth)

### Page header
- Title: **Manage reviews**
- Subtitle: "Manage customers' reviews on your store and approve qualified reviews."
- Top-right buttons: **Export reviews**, **Import reviews** (Import → `/embed/collect-reviews/import-reviews`)

### Tabs
**All** (default) · Published · Unpublished · **Recycle bin** *(now a tab, not a separate page)*

### Toolbar
- Search box: "Search by product name or review content"
- Filter chips: **Rate · Status · Product · Customer · Source · Type · Date**
- Sort by: **Date / Rating / Review with media**, direction Newest first / Oldest first

### Table columns
[checkbox] · Product · Rating · Content · Created · Status · Actions

### Row inline action icons (3, with tooltips)
1. **Featured review** (heart)
2. **Pin review** (pin)
3. **Reply** *(new — not in current guide)*

### Row "more actions" menu (…)
- Request to edit review
- Add / Remove verified badge (toggle)
- Add to testimonial *(singular)*
- Delete

### Row indicators
- **File Uploaded** badge — review has photo / video media
- **Source** badges (e.g. AliExpress logo) — for imported reviews

### Bulk action bar (appears when one or more reviews are selected)
- "*N* selected" + **Select all reviews in this store**
- Actions: **Publish · Unpublish · Mark as verified · Delete selected reviews**

### Pagination
"Total: *N* reviews" · Previous / Page X / Next · Items per page (10 / 20 / 50 / 100)

---

## B. What the current guide already covers (and is still correct)

- Heart icon → Featured review (auto-shown in Review carousel & Review sidebar; no quantity limit)
- Pin icon → pins review at top of review box
- Toggle Published / Unpublished
- "Add to testimonial" — present, but rename to singular
- Recycle bin — concept still valid

## C. What's outdated / wrong

| # | Current guide | Reality in app | Fix |
|---|---|---|---|
| 1 | "Manage Reviews section accessible from the **left-hand menu**" | Top-level nav `Manage / Collect / Branding / Display / Analytics / Settings / Recommended apps` (admin restructured) | Update navigation language and screenshot |
| 2 | Tabs implied: Published / Unpublished only | Tabs are **All / Published / Unpublished / Recycle bin** | Document all 4 tabs; default = All |
| 3 | Recycle bin described as separate page | Recycle bin is now a **tab** on Manage reviews | Either merge `/manage-reviews/recycle-bin` page into here, or keep that page but reflect that entry is via a tab |
| 4 | More menu: only "Add verified badge" + "Add to testimonials" listed | Menu has **Request to edit · Add/Remove verified badge · Add to testimonial · Delete** | List all four; "Request to edit review" already has its own page — link to it |
| 5 | "Add to testimonials" (plural) | App copy is **"Add to testimonial"** (singular) | Match app copy |
| 6 | All screenshots | Layout, icons, badges, and Polaris styling have changed | Recapture every screenshot |

## D. New things missing from the guide entirely

1. **Export reviews** button (top-right) — what it exports, file format
2. **Import reviews** button (top-right) — links to consolidated import page (Shopify / AliExpress / Amazon / CSV / Shopee / CJ Dropshipping…). Note: import flows are now one page in the app, while guide still has 3 separate pages — separate cleanup, but at minimum mention the new entry point here
3. **Search** by product name or review content
4. **Filter set**: Rate / Status / Product / Customer / Source / Type / Date — explain each
5. **Sort**: by Date / Rating / Review with media; Newest / Oldest first
6. **Reply icon** on each row (third inline action) — was previously inside the more-menu or detail page; now a one-click row action
7. **Bulk-action bar** when reviews are selected: Publish / Unpublish / Mark as verified / Delete + "Select all reviews in this store"
8. **File Uploaded** badge — visual indicator that a review has photo/video media
9. **Source** badge per review (AliExpress, Shopee, etc.) — reflects imported reviews
10. **Pagination & items per page** (10 / 20 / 50 / 100)

## E. Suggested new page outline

1. Open Manage reviews (Manage → Reviews)
2. Page overview (header, Export/Import, banner area)
3. Tabs: All / Published / Unpublished / Recycle bin
4. Search, Filter, Sort
5. Review row anatomy (Product, Rating, Content, Created, Status, Actions, badges)
6. Per-row actions
   - Featured review (heart)
   - Pin review (pin)
   - Reply
   - More menu → Request to edit · Verified badge · Add to testimonial · Delete
7. Bulk actions (with screenshot of selection bar)
8. Pagination
9. Cross-links: Reply to reviews · Request to edit reviews · Recycle bin · Analytics · Import / Export reviews

---

## F. Open questions before we ship the rewrite

- Does **Export reviews** open a dialog (format options) or download immediately? Need to click and capture.
- Does **clicking a row** open a detail / edit panel? On my session it didn't — verify on a clean reload.
- Are there sub-tabs or differences in column set inside **Recycle bin** (e.g. "Restore" action)? Need to check.
- Confirm whether the Reply icon opens a modal on this page or navigates to `/manage-reviews/reply-to-reviews` flow.
