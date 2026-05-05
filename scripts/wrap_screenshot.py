#!/usr/bin/env python3
"""
Wrap a raw screenshot into the project's gradient canvas (per guide-screenshot skill).

Usage:
  wrap_screenshot.py --img raw.png --out final.png \
                     --crop sx,sy,sw,sh \
                     [--highlight rx,ry,rw,rh]
"""
import argparse
from PIL import Image, ImageDraw, ImageFilter

CANVAS_W, CANVAS_H = 3200, 1800
RADIUS = 24
INNER_PAD_W, INNER_PAD_H = 460, 320
GRADIENT_STOPS = [(0.0, (184, 212, 240)), (0.5, (232, 197, 229)), (1.0, (245, 212, 184))]
SHADOW_BLUR = 80
SHADOW_OFFSET = 36
SHADOW_ALPHA = 46  # ~0.18 * 255
HL_COLOR = (255, 107, 107)
HL_OFFSET = 14
HL_RADIUS = 14
HL_LINE = 6
HL_GLOW_BLUR = 36


def linear_gradient(w, h):
    img = Image.new("RGB", (w, h))
    px = img.load()
    diag = w + h
    for y in range(h):
        for x in range(w):
            t = (x + y) / diag
            for i in range(len(GRADIENT_STOPS) - 1):
                t0, c0 = GRADIENT_STOPS[i]
                t1, c1 = GRADIENT_STOPS[i + 1]
                if t0 <= t <= t1:
                    f = (t - t0) / (t1 - t0)
                    px[x, y] = tuple(int(c0[k] + (c1[k] - c0[k]) * f) for k in range(3))
                    break
    return img


def linear_gradient_fast(w, h):
    """Vector gradient using two pixels-per-row buffer."""
    grad = Image.new("RGB", (w, h))
    pixels = grad.load()
    diag = (w - 1) + (h - 1)
    row_lookup = []
    for y in range(h):
        row_lookup.append(y)
    for y in range(h):
        for x in range(w):
            t = (x + y) / diag
            for i in range(len(GRADIENT_STOPS) - 1):
                t0, c0 = GRADIENT_STOPS[i]
                t1, c1 = GRADIENT_STOPS[i + 1]
                if t0 <= t <= t1:
                    f = (t - t0) / (t1 - t0)
                    pixels[x, y] = (
                        int(c0[0] + (c1[0] - c0[0]) * f),
                        int(c0[1] + (c1[1] - c0[1]) * f),
                        int(c0[2] + (c1[2] - c0[2]) * f),
                    )
                    break
    return grad


def make_gradient(w, h):
    """Diagonal gradient via building a 1D strip then resizing."""
    diag = w + h
    strip = Image.new("RGB", (diag, 1))
    sp = strip.load()
    for x in range(diag):
        t = x / (diag - 1)
        for i in range(len(GRADIENT_STOPS) - 1):
            t0, c0 = GRADIENT_STOPS[i]
            t1, c1 = GRADIENT_STOPS[i + 1]
            if t0 <= t <= t1:
                f = (t - t0) / (t1 - t0)
                sp[x, 0] = (
                    int(c0[0] + (c1[0] - c0[0]) * f),
                    int(c0[1] + (c1[1] - c0[1]) * f),
                    int(c0[2] + (c1[2] - c0[2]) * f),
                )
                break
    canvas = Image.new("RGB", (w, h))
    cp = canvas.load()
    for y in range(h):
        for x in range(w):
            cp[x, y] = sp[x + y, 0]
    return canvas


def round_mask(w, h, r):
    mask = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=r, fill=255)
    return mask


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--img", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--crop", required=True, help="sx,sy,sw,sh")
    ap.add_argument("--highlight", default=None, help="rx,ry,rw,rh")
    args = ap.parse_args()

    sx, sy, sw, sh = map(int, args.crop.split(","))
    has_hl = bool(args.highlight)
    if has_hl:
        rx, ry, rw, rh = map(int, args.highlight.split(","))

    src = Image.open(args.img).convert("RGB")
    sub = src.crop((sx, sy, sx + sw, sy + sh))

    max_w = CANVAS_W - INNER_PAD_W
    max_h = CANVAS_H - INNER_PAD_H
    k = min(max_w / sw, max_h / sh)
    dw = round(sw * k)
    dh = round(sh * k)
    dx = (CANVAS_W - dw) // 2
    dy = (CANVAS_H - dh) // 2

    sub_resized = sub.resize((dw, dh), Image.LANCZOS)

    canvas = make_gradient(CANVAS_W, CANVAS_H)

    # Drop shadow under the white card
    card_mask = round_mask(dw, dh, RADIUS)
    shadow = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    sh_layer = Image.new("RGBA", (dw + 4 * SHADOW_BLUR, dh + 4 * SHADOW_BLUR), (0, 0, 0, 0))
    sh_mask = Image.new("L", sh_layer.size, 0)
    ImageDraw.Draw(sh_mask).rounded_rectangle(
        (2 * SHADOW_BLUR, 2 * SHADOW_BLUR, 2 * SHADOW_BLUR + dw - 1, 2 * SHADOW_BLUR + dh - 1),
        radius=RADIUS,
        fill=SHADOW_ALPHA,
    )
    sh_mask = sh_mask.filter(ImageFilter.GaussianBlur(SHADOW_BLUR / 2))
    sh_layer.putalpha(sh_mask)
    shadow.paste(sh_layer, (dx - 2 * SHADOW_BLUR, dy - 2 * SHADOW_BLUR + SHADOW_OFFSET), sh_layer)
    canvas_rgba = canvas.convert("RGBA")
    canvas_rgba = Image.alpha_composite(canvas_rgba, shadow)

    # White card
    white = Image.new("RGBA", (dw, dh), (255, 255, 255, 255))
    white.putalpha(card_mask)
    canvas_rgba.paste(white, (dx, dy), white)

    # Subimage clipped to rounded card
    sub_rgba = sub_resized.convert("RGBA")
    sub_rgba.putalpha(card_mask)
    canvas_rgba.paste(sub_rgba, (dx, dy), sub_rgba)

    # Highlight
    if has_hl:
        off = round(HL_OFFSET * k)
        line = max(4, round(HL_LINE * k))
        radius = round(HL_RADIUS * k)
        hx = dx + round((rx - sx) * k) - off
        hy = dy + round((ry - sy) * k) - off
        hw = round(rw * k) + off * 2
        hh = round(rh * k) + off * 2
        glow_blur = round(HL_GLOW_BLUR * k)

        # Glow
        pad = glow_blur * 2 + line
        glow_layer = Image.new("RGBA", (hw + pad * 2, hh + pad * 2), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow_layer)
        gd.rounded_rectangle(
            (pad, pad, pad + hw - 1, pad + hh - 1),
            radius=radius,
            outline=HL_COLOR + (140,),
            width=line,
        )
        glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(glow_blur / 2))
        canvas_rgba = Image.alpha_composite(
            canvas_rgba,
            _shift(glow_layer, hx - pad, hy - pad, CANVAS_W, CANVAS_H),
        )

        # Solid outline
        outline_layer = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
        od = ImageDraw.Draw(outline_layer)
        od.rounded_rectangle(
            (hx, hy, hx + hw - 1, hy + hh - 1),
            radius=radius,
            outline=HL_COLOR + (255,),
            width=line,
        )
        canvas_rgba = Image.alpha_composite(canvas_rgba, outline_layer)

    canvas_rgba.convert("RGB").save(args.out, "PNG", optimize=True)
    print(f"wrote {args.out} ({CANVAS_W}x{CANVAS_H})")


def _shift(layer, x, y, W, H):
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(layer, (x, y), layer)
    return out


if __name__ == "__main__":
    main()
