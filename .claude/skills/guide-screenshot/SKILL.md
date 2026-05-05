---
name: guide-screenshot
description: Use this skill whenever taking a screenshot of any admin / settings / dashboard UI for documentation or user guides. Produces a beautified mockup-style image with a soft pastel gradient background, rounded corners, drop shadow, and an optional red highlight box around a target element. Triggers on requests like "chụp ảnh trang …", "screenshot màn hình …", "capture the settings page", "take a picture of the admin UI", or any Playwright screenshot task in this project — regardless of which product, app, or feature the page belongs to.
---

# guide-screenshot

Standard screenshot style for the user guide. **Always apply this skill** when capturing any settings / admin / dashboard UI – never return a raw `browser_take_screenshot` output as the final asset.

Works for any product, any app, any feature. The skill is product-agnostic.

## Output specs

- Canvas: **3200 × 1800** (16:9 landscape) — fixed, regardless of inner content shape
- Background: pastel gradient `#B8D4F0` → `#E8C5E5` → `#F5D4B8` at 135°
- App content: scaled to fit inside `(CANVAS_W − 460) × (CANVAS_H − 320)` — leaves generous gradient breathing room on all sides
- Card: rounded corners (`24px`), white fill, soft drop shadow (`rgba(0,0,0,0.18)`, blur `80`, offset-y `36`)
- Optional highlight: coral outline (`#FF6B6B`) with soft glow + offset around a focus element

**Capture scope rule:** every `browser_take_screenshot` call must capture only the Playwright browser's viewport content — never the host OS desktop, other windows, or anything outside the browser.
- Never use OS-level screenshot tools (`screencapture`, `import`, etc.) — only the Playwright MCP screenshot tool.
- `fullPage: false` by default.
- The Playwright browser may be resized larger than the user's screen (e.g. 3200×2160) for HD capture — that's fine because Playwright always captures from inside its own browser context, never the host desktop.

## Reference example

The canonical look is captured in `reference.png` in this folder (Air Reviews "Manage reviews" page with the **Trash** tab highlighted). Match it.

Key observations, in priority order:

- **Crop boundary** — start at the page panel header (title + subtitle), end at the last meaningful content row. No top nav, no left sidebar, no Shopify chrome, no empty scroll area below.
- **Padding inside the canvas** — the inner screenshot occupies ~70-80% of the canvas; the gradient frame is part of the look.
- **Inside margin** — leave breathing room between the rounded card edge and the actual content. Heading text must not sit right against the corner. See "Margin rule" below.
- **Highlight treatment** — coral/pink rounded outline + soft glow + small offset from the element. Rounded corners on the outline.
- **PII masking** — `first***last` for names; mask store name, merchant email, customer PII; preserve product images, review photos.
- **No store identifiers** — no Shopify top bar, no `*.myshopify.com`, no shop logo in frame.

## Must-follow rules

1. **Tight crop, but not too tight (margin rule).** Capture just enough to convey the feature — trim empty sections, unrelated chrome, and grey scroll areas. **But** leave breathing room *inside* the rounded card so heading text and content don't touch the corners or edges. Concrete checks:
   - Top of the cropped panel must show ~30-50 source pixels of grey/white space above the first heading. If the heading sits right under the rounded corner, increase top padding (extend `sy` downward and shrink `sh`, or add an inside-card grey strip at the top — see Step 4 in the workflow).
   - Bottom of the cropped panel must end on a clean section boundary — never bisect a card or include a 1-pixel sliver of the next section. Keep ≥30 source pixels of grey gap below the last visible card.
   - Left/right: the rounded card edge must not clip text glyphs.

2. **Always keep the pastel gradient background.** Never white, transparent, or flat color. Gradient `#B8D4F0` → `#E8C5E5` → `#F5D4B8` at 135° is the project signature.

3. **Mask personal and store-identifying info before capture.**
   - Store name / shop handle (e.g. `abby-florist-store`, URLs in breadcrumbs/top bar)
   - Merchant / staff names, emails, avatars
   - Customer names, emails, phone numbers, order IDs
   - API keys, tokens, billing details

   Replace with neutral placeholders ("Your store", "Customer A", `••••`) or `first***last`. For the merchant greeting on the Air Reviews home, replace `Hi <real name>! 👋` with `Hi there! 👋`.

   Quick masking snippet via `browser_evaluate` (target an element ref to scope inside the iframe):
   ```js
   (el) => { el.textContent = 'Hi there! 👋'; }
   ```

4. **Sharpness via iframe zoom.** When the captured page is rendered inside an iframe (Shopify embedded apps), set `iframeBody.style.zoom = '2'` *before* capture so the content rasterises at 2× its CSS size. Drawing the captured pixels 1:1 into the canvas (no further upscaling) preserves crisp text. Without this, scaling a low-res viewport screenshot up to 3200 px makes everything blurry.

## Workflow with Playwright MCP

The setup is: capture the host page at large viewport with iframe content zoomed 2× → measure bounding boxes in CSS pixels → convert to source-image pixel coords → render into a fixed 3200×1800 canvas via a local `wrap.html` you serve over HTTP.

### Step 0 – Start a local HTTP server

`file://` is blocked by Chromium. Serve the project root over HTTP:
```bash
python3 -m http.server 8765 > /tmp/wrap-server.log 2>&1 &
```
Stop it during cleanup.

### Step 1 – Resize Playwright + navigate + mask + zoom 2×

```
mcp__playwright__browser_resize           → 3200 × 2160
mcp__playwright__browser_navigate         → admin URL
mcp__playwright__browser_wait_for         → time: 3 (let iframe load)
mcp__playwright__browser_snapshot         → find ref of greeting / PII / focus elements
mcp__playwright__browser_evaluate         → mask greeting AND apply iframe body zoom 2:
   (el) => {
     el.textContent = 'Hi there! 👋';
     el.ownerDocument.body.style.zoom = '2';
   }
mcp__playwright__browser_wait_for         → time: 1 (let zoom settle)
```

The iframe body is cross-origin from the host page, so zoom must be applied via `el.ownerDocument.body.style.zoom = '2'` where `el` is *any* element inside the iframe (use the masked greeting element).

### Step 2 – Measure bounding boxes (CSS px, inside iframe)

For each shot you need the panel content rect and any focus-element rect, in iframe-relative CSS coords:

```js
(el) => {
  const r = el.getBoundingClientRect();
  return { x: r.x, y: r.y, w: r.width, h: r.height };
}
```

For the Air Reviews homepage, the panel content wrapper is `Polaris-Page__Content` (a child of the iframe `<main>`). Other apps have similar wrappers.

### Step 3 – Convert CSS coords to source-image pixel coords

The host page reports `window.devicePixelRatio = 0.9` (Shopify admin scaling). The screenshot file is sized at the Playwright viewport (3200×2160) regardless. Conversion:

```
viewport_css_x = iframe_css_x + iframe.x         // iframe.x ≈ 240 in Shopify admin
viewport_css_y = iframe_css_y + iframe.y         // iframe.y ≈ 113
pixel_x        = viewport_css_x * (3200 / 3555)  // ≈ * 0.9
pixel_y        = viewport_css_y * (2400 / 2160)  // ≈ * 0.9
```

Verify by spot-checking that the panel pixel rect lines up with what you see in the raw screenshot.

For Air Reviews (Shopify admin, viewport 3200×2160, iframe zoom 2):
- Panel: `sx=846, sy=102, sw=1710, sh=<varies by state>`
- `sh` for full panel (Avada footer in view): ~1740
- `sh` cropped above Helpdesk (e.g. for step-card focus): ~1220 (Step 1 expanded), ~1320 (Step 2 expanded)

### Step 4 – Capture raw HD shots

```
mcp__playwright__browser_take_screenshot → raw-<slug>.png  (full viewport, no clip)
```

Take one raw per state (e.g. one per expanded step). Click rows / change UI state via `browser_evaluate (el) => el.click()` between shots — the `browser_click` tool can fail with `intercepts pointer events` when iframe zoom is active, so prefer the JS-click route.

### Step 5 – Wrap each raw into the gradient canvas

Write `wrap.html` next to the raw PNGs:

```html
<!doctype html>
<html><body style="margin:0;background:#000">
<canvas id="c"></canvas>
<script>
const p = new URLSearchParams(location.search);
const file = p.get('img');
const SX = +p.get('sx'), SY = +p.get('sy'), SW = +p.get('sw'), SH = +p.get('sh');
const HAS_HL = p.has('rx');
const RX = +p.get('rx'), RY = +p.get('ry'), RW = +p.get('rw'), RH = +p.get('rh');

const CANVAS_W = 3200, CANVAS_H = 1800, RADIUS = 24;
const canvas = document.getElementById('c');
canvas.width = CANVAS_W; canvas.height = CANVAS_H;
const ctx = canvas.getContext('2d');

const grad = ctx.createLinearGradient(0, 0, CANVAS_W, CANVAS_H);
grad.addColorStop(0, '#B8D4F0');
grad.addColorStop(0.5, '#E8C5E5');
grad.addColorStop(1, '#F5D4B8');
ctx.fillStyle = grad;
ctx.fillRect(0, 0, CANVAS_W, CANVAS_H);

function roundRect(c, x, y, w, h, r) {
  c.beginPath();
  c.moveTo(x+r,y); c.lineTo(x+w-r,y); c.quadraticCurveTo(x+w,y,x+w,y+r);
  c.lineTo(x+w,y+h-r); c.quadraticCurveTo(x+w,y+h,x+w-r,y+h);
  c.lineTo(x+r,y+h);   c.quadraticCurveTo(x,y+h,x,y+h-r);
  c.lineTo(x,y+r);     c.quadraticCurveTo(x,y,x+r,y); c.closePath();
}

const img = new Image();
img.onload = () => {
  const maxW = CANVAS_W - 460, maxH = CANVAS_H - 320;
  const k = Math.min(maxW / SW, maxH / SH);
  const dw = Math.round(SW * k), dh = Math.round(SH * k);
  const dx = Math.round((CANVAS_W - dw) / 2), dy = Math.round((CANVAS_H - dh) / 2);

  // shadow + white card
  ctx.save();
  ctx.shadowColor = 'rgba(0,0,0,0.18)'; ctx.shadowBlur = 80; ctx.shadowOffsetY = 36;
  roundRect(ctx, dx, dy, dw, dh, RADIUS);
  ctx.fillStyle = '#fff'; ctx.fill();
  ctx.restore();

  // clip + draw image at 1:1 (after k-scale)
  ctx.save();
  roundRect(ctx, dx, dy, dw, dh, RADIUS);
  ctx.clip();
  ctx.imageSmoothingEnabled = true;
  ctx.imageSmoothingQuality = 'high';
  ctx.drawImage(img, SX, SY, SW, SH, dx, dy, dw, dh);
  ctx.restore();

  // optional red highlight
  if (HAS_HL) {
    const off = 14 * k;
    const hx = dx + (RX - SX) * k - off;
    const hy = dy + (RY - SY) * k - off;
    const hw = RW * k + off * 2, hh = RH * k + off * 2, hr = 14 * k;
    ctx.save(); // glow
    ctx.shadowColor = 'rgba(255,107,107,0.55)'; ctx.shadowBlur = 36 * k;
    roundRect(ctx, hx, hy, hw, hh, hr); ctx.stroke();
    ctx.restore();
    ctx.save(); // solid
    ctx.strokeStyle = '#FF6B6B'; ctx.lineWidth = Math.max(4, 6 * k);
    roundRect(ctx, hx, hy, hw, hh, hr); ctx.stroke();
    ctx.restore();
  }
  document.title = 'ready';
};
img.src = file;
</script>
</body></html>
```

For each shot, navigate Playwright to the wrap URL with crop + optional highlight params, then element-screenshot the canvas:

```
mcp__playwright__browser_resize           → 3300 × 1900   (>= canvas size)
mcp__playwright__browser_navigate         → http://localhost:8765/wrap.html?img=raw-X.png&sx=846&sy=102&sw=1710&sh=1220&rx=948&ry=1143&rw=175&rh=50
mcp__playwright__browser_take_screenshot  → final-<slug>.png  (target: 'canvas')
```

The element-screenshot of the `<canvas>` produces a pixel-exact 3200×1800 PNG.

### Step 6 – Cleanup

```bash
rm raw-*.png wrap.html
kill <python http.server PID>
```

Keep only `final-<slug>.png` files.

## Naming convention

Final files: `final-<area>-<screen>-<action>.png` (kebab-case). Examples:
- `final-quickstart-homepage.png`
- `final-quickstart-step1.png`
- `final-quickstart-step2.png`
- `final-settings-general-overview.png`

Save in project root unless the user specifies a folder.

## When to deviate

- User explicitly asks for "raw" / "no background" / "ảnh gốc" → skip the wrapper.
- User provides a different gradient/brand palette → use theirs but keep the layout (rounded corners, shadow, centered, 16:9).
- Page is clearly NOT a settings/admin/dashboard UI (e.g. public marketing page, mobile app screen) → ask the user whether to still apply the skill.
