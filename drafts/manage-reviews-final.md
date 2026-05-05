# Manage reviews

The **Manage reviews** page is where you moderate every review in your store — published, unpublished, and deleted. From a single list you can search, filter, approve, hide, reply, mark as verified, restore, or remove reviews, and export the data when you need it.

> Open it from the app menu: **AG Product Reviews → Manage reviews**.

---

## Page overview

The page is split into four areas:

1. **Header** — page title, **Export reviews** and **Import reviews** buttons.
2. **Tabs** — *All*, *Published*, *Unpublished*, *Recycle bin*.
3. **Toolbar** — search, filters, sort.
4. **Reviews table** — every review with inline and bulk actions, plus pagination.

[//]: # (Screenshot: full Manage reviews page with all areas labelled)

---

## Tabs

| Tab | What it shows |
|---|---|
| **All** | Every review except deleted ones (default view). |
| **Published** | Reviews currently visible on your storefront. |
| **Unpublished** | Reviews hidden from your storefront — still saved, not deleted. |
| **Recycle bin** | Deleted reviews. Kept here so you can restore them, or delete them permanently. |

Switching tabs only changes the status filter; your search, filter, and sort stay applied.

---

## Search, filter, and sort

### Search

Click the **search icon** in the toolbar to open the search box. You can search by **product name** or by any text inside the **review content**.

### Filter

After opening the search box, the filter chips appear underneath. You can combine any of them:

- **Rate** — show reviews with a specific star rating.
- **Status** — published / unpublished.
- **Product** — limit to one or more products.
- **Customer** — find reviews left by a specific reviewer.
- **Source** — where the review came from (e.g. AliExpress, Shopee, customer-submitted).
- **Type** — text-only, with photos, with videos, etc.
- **Date** — created within a date range.

### Sort

Click the **sort icon** to change the order of the list:

- **Sort by:** Date · Rating · Review with media
- **Direction:** Newest first or Oldest first

[//]: # (Screenshot: toolbar with search box open, filter chips visible, and sort dropdown expanded)

---

## The reviews table

Each row shows:

| Column | Description |
|---|---|
| Checkbox | Select the review for a bulk action. |
| **Product** | Product image, name, and a small badge for the **review source** (AliExpress, Shopee, By Customer…) and any **media badge** like *File Uploaded* when the review has photos or videos. |
| **Rating** | Star rating left by the customer. |
| **Content** | The review text. Long content collapses with a *See more* link. |
| **Created** | Date the review was submitted. |
| **Status** | Published or Unpublished. |
| **Actions** | Quick actions (see below). |

[//]: # (Screenshot: a single row with each column annotated)

---

## Per-review actions

Every row has three quick-action icons plus a more-actions menu (**⋯**).

### Quick actions

- **Featured review** *(heart icon)* — featured reviews are automatically displayed on the **Review carousel** and **Review sidebar** widgets. There is no limit on how many reviews you can feature.
- **Pin review** *(pin icon)* — pinned reviews are shown at the **top of your review box**, so customers see them first. Use it to promote your strongest reviews.
- **Reply** *(speech-bubble icon)* — opens an inline reply box right under the row. Type your response and send. Your reply will be displayed below the original review on your storefront.

[//]: # (Screenshot: row with the three quick-action icons highlighted)

### More actions menu (⋯)

- **Request to edit review** — sends an email to the reviewer asking them to update their review (for example, to fix a typo or add more detail). See [Request to edit reviews](request-to-edit-reviews.md).
- **Add verified badge / Remove verified badge** — toggles a small verification tick next to the reviewer's name.
- **Add to testimonial** — copies the review into your **Testimonials** so you can showcase it as a brand testimonial alongside product reviews.
- **Delete** — moves the review to the **Recycle bin** (it is not erased permanently).

[//]: # (Screenshot: more-actions menu open on a review row)

### Publish / Unpublish

To toggle a review's status, click the **status pill** in the *Status* column or use the bulk actions described below.

---

## Bulk actions

Tick the checkbox on one or more rows — or use the master checkbox in the table header — and an **action bar** appears at the top of the table. The bar shows how many reviews are selected, plus a link to **select all reviews in this store** (so you can act on the whole catalog, not just the current page).

### From All / Published / Unpublished tabs

- **Publish**
- **Unpublish**
- **Mark as verified**
- **Delete selected reviews**

### From the Recycle bin tab

- **Restore selected reviews** — moves them back to the *All* tab with their previous status.
- **Delete selected reviews** — removes them permanently. This cannot be undone.

[//]: # (Screenshot: bulk action bar with three reviews selected)

---

## Recycle bin

The **Recycle bin** tab keeps every review you have deleted from the *All / Published / Unpublished* tabs.

You can:

- **Restore** a review (per-row in the more-actions menu, or in bulk).
- **Delete** it permanently.

The bulk-action bar in this tab is reduced to **Restore selected reviews** and **Delete selected reviews**. *Add to testimonial* is disabled here — restore the review first if you want to add it.

> Permanently deleted reviews cannot be recovered, so empty the Recycle bin only when you are sure.

---

## Export reviews

Click **Export reviews** in the page header to open the export dialog.

1. **Choose a format**
   - **XLSX** — best for editing in Excel / Google Sheets, or for re-importing.
   - **XML (Google Merchant)** — for syndicating reviews to Google Merchant Center.

2. **Choose what to export**
   - **All reviews** — every review in your store.
   - **Selected reviews** — only the rows you ticked before opening the dialog.
   - **Reviews with status** — Published only, Unpublished only, etc.
   - **Reviews with rating** — for example, only 5-star reviews.
   - **Reviews by selected products** — only reviews on specific products.

3. **(Optional)** Tick **Receive results via email** to have the file sent to your store email when it's ready — useful for stores with thousands of reviews where the export takes longer.

4. Click **Export**.

[//]: # (Screenshot: Export reviews modal with format and scope options)

---

## Import reviews

Click **Import reviews** in the page header to go to the **Import reviews** page, where you can bring reviews in from AliExpress, Amazon, Shopee, CJ Dropshipping, an XLSX/CSV file, or a Shopify product export. See the [Import reviews](../collect-reviews/import-reviews.md) guide for the full walkthrough.

---

## Pagination

At the bottom of the table you'll find:

- **Total reviews** — the number of reviews matching the current tab and filters.
- **Page navigation** — Previous / Page X / Next.
- **Items per page** — 10, 20, 50, or 100.

---

## Tips

- Use **Featured + Pin** together to put your best reviews front-and-centre on every storefront widget.
- Set **Sort → Review with media** to quickly find reviews with photos or videos when you're curating featured content.
- Use **Filter → Source** to spot imported reviews if you want to clean them up before a campaign.
- Need to remove many reviews at once? Tick them, click **Delete selected reviews**, and use the **Recycle bin** as a safety net for 30 days.

---

## Related guides

- [Reply to reviews](reply-to-reviews.md)
- [Request to edit reviews](request-to-edit-reviews.md)
- [Recycle bin](recycle-bin.md)
- [Analytics](analytics.md)
- [Import reviews](../collect-reviews/import-reviews.md)
