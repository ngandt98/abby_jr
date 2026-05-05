---
description: >-
  The Review carousel turns your reviews into a slideshow you can drop on any
  page — homepage, collection page, landing page — to build social proof beyond
  the product page.
---

# Review carousel

## **1. Enable Review carousel**

Head to "**Display reviews**" section on the left side menu.

Locate the "**Review carousel**" feature under the **Advanced** group, and click "**Setup**".

Toggle the switch in the page header (next to the **Review carousel** title) to enable the widget.

[//]: # (Screenshot TODO: Review carousel page header with the on/off toggle highlighted)

## **2. Positioning the Carousel**

You can place the carousel using either the theme editor or a snippet of code.

### **2.1 Method #1: Select position (theme editor)**

* **Step 1** — Click "**Theme settings**" to open the Shopify theme editor.
* **Step 2** — Select the page where you want the carousel to appear (e.g. Home page, Collection page, Product page).
* **Step 3** — At the position you want, choose **Add block > Apps > Review Carousel Widget**.
* **Step 4** — Click **Save** to apply the changes.

> The block exposes a **Heading** field in the theme editor sidebar — that's where you change the carousel's heading text. Inside the app, only the heading **color** is configurable (see section 3.1).

[//]: # (Screenshot TODO: Shopify theme editor with the Add block menu open and Review Carousel Widget highlighted)

### **2.2 Method #2: Snippet code**

Use this if you want the carousel in a custom location your theme blocks can't reach.

* Copy the snippet from the app:

```html
<div class="AirReviews-Widget AirReviews-Widget--Carousel"></div>
```

* Go to "**Online Store**" → "**Themes**" → click "**Actions**" → "**Edit code**".
* Paste the snippet into the target template at the position you want.
* Save the file and view the carousel on your storefront.

[//]: # (Screenshot TODO: Method #2 Snippet code block in the app with the copy icon)

## **3. Customize Carousel Widget**

### **3.1 Heading text color**

Pick the color for the carousel widget's heading. Default is `#000000`.

[//]: # (Screenshot TODO: Heading text color picker open)

### **3.2 Display**

Toggle these checkboxes to control what the carousel shows:

* **Hide carousel Images** — exclude the photos attached to each review.
* **Hide footer section** — remove the footer area from the widget.
* **Show navigation button on mobile** — show the previous/next arrows on mobile devices.
* **Auto play** — automatically advance to the next review on a timer.
* **Show featured reviews only** — display only reviews you have marked as **Featured**.
* **Show product reviews only** — when the carousel is placed on a product page, only show reviews of the current product instead of pulling from the whole store.

[//]: # (Screenshot TODO: Display section with all six checkboxes visible)

## **4. Advanced settings**

Open **Advanced settings** at the bottom of the page to fine-tune the look beyond the heading color.

* **Custom CSS** — paste your own CSS to style the carousel beyond what the built-in fields offer. Best for merchants comfortable with CSS. Example:

```css
.AirReviews-Carousel__Header {
  color: #FFFFFF !important;
}
```

[//]: # (Screenshot TODO: Advanced settings expanded showing the Custom CSS textarea)

***

_Once enabled and positioned, the Review carousel surfaces your strongest reviews wherever shoppers browse — turning customer voice into social proof at every step of the journey._
