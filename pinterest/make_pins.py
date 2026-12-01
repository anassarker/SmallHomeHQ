#!/usr/bin/env python3
"""Compose Small Home HQ Pinterest pins: 1000x1500, photo + bold title band."""
from PIL import Image, ImageDraw, ImageFont
import os, glob

BASE = os.path.expanduser("~/workspace/small-home-sorted")
ASSETS = os.path.join(BASE, "src/assets")
RAW = os.path.join(BASE, "pinterest/raw")
OUT = os.path.join(BASE, "pinterest/pins")
os.makedirs(OUT, exist_ok=True)

W, H = 1000, 1500
CREAM = (250, 247, 242)
TERRA = (176, 84, 48)       # deep terracotta band
TERRA_DARK = (140, 62, 34)
INK = (43, 36, 30)          # warm near-black text
SAGE = (94, 110, 82)

FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_SEMI = "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf"
if not os.path.exists(FONT_SEMI):
    FONT_SEMI = FONT_BOLD

def alt(name):
    hits = sorted(glob.glob(os.path.join(RAW, f"*{name}*.jpg")))
    return hits[0]

def crop_to(img, tw, th, fx=0.5, fy=0.5):
    """Crop img to aspect tw:th, focal point fx/fy (0..1), resize to tw,th."""
    iw, ih = img.size
    target = tw / th
    cur = iw / ih
    if cur > target:
        nw = int(ih * target); nh = ih
    else:
        nw = iw; nh = int(iw / target)
    x0 = int((iw - nw) * fx); y0 = int((ih - nh) * fy)
    return img.crop((x0, y0, x0 + nw, y0 + nh)).resize((tw, th), Image.LANCZOS)

def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def draw_hook(draw, text, cx, y, maxw, avail_h, color, max_size=94, min_size=54):
    """Fit hook into avail_h (max 3 lines), draw from y, return end y."""
    size = max_size
    while size > min_size:
        f = ImageFont.truetype(FONT_BOLD, size)
        lines = wrap(draw, text, f, maxw)
        lh = int(size * 1.16)
        if len(lines) <= 3 and len(lines) * lh <= avail_h:
            break
        size -= 4
    f = ImageFont.truetype(FONT_BOLD, size)
    lines = wrap(draw, text, f, maxw)
    lh = int(size * 1.16)
    # vertically center the hook block inside avail_h
    y = y + max(0, (avail_h - len(lines) * lh) // 2)
    for l in lines:
        draw.text((cx, y), l, font=f, fill=color, anchor="ma")
        y += lh
    return y

def brand(draw, cx, y, color):
    f = ImageFont.truetype(FONT_SEMI, 30)
    draw.text((cx, y), "S M A L L   H O M E   H Q", font=f, fill=color, anchor="ma")

BAND = 430  # title band height
PHOTO_H = H - BAND

def design_bottom(photo, hook, out, fx=0.5, fy=0.5):
    img = Image.new("RGB", (W, H), CREAM)
    img.paste(crop_to(Image.open(photo).convert("RGB"), W, PHOTO_H, fx, fy), (0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([0, PHOTO_H, W, H], fill=CREAM)
    d.rectangle([0, PHOTO_H, W, PHOTO_H + 10], fill=TERRA)
    draw_hook(d, hook, W // 2, PHOTO_H + 18, W - 120, BAND - 100, INK)
    brand(d, W // 2, H - 56, TERRA_DARK)
    img.save(out, quality=92)
    print(out, img.size)

def design_top(photo, hook, out, fx=0.5, fy=0.5):
    img = Image.new("RGB", (W, H), TERRA)
    img.paste(crop_to(Image.open(photo).convert("RGB"), W, PHOTO_H, fx, fy), (0, BAND))
    d = ImageDraw.Draw(img)
    draw_hook(d, hook, W // 2, 16, W - 120, BAND - 96, (255, 255, 255))
    brand(d, W // 2, BAND - 58, (255, 232, 214))
    img.save(out, quality=92)
    print(out, img.size)

A = lambda n: os.path.join(ASSETS, n)

# Under-sink
design_bottom(A("under-sink-organizer-around-pipes.jpg"),
              "Under-Sink Storage That Fits the Pipes", f"{OUT}/pin-01.jpg", fx=0.5, fy=0.55)
design_top(alt("alt-under-sink"),
           "Measure These 5 Things First", f"{OUT}/pin-02.jpg", fx=0.5, fy=0.45)
# 3 drawers
design_bottom(A("organize-kitchen-only-3-drawers.jpg"),
              "Only 3 Drawers? One Job Each", f"{OUT}/pin-03.jpg", fx=0.5, fy=0.5)
design_top(alt("alt-3-drawers"),
           "The 3-Drawer Kitchen Plan That Works", f"{OUT}/pin-04.jpg", fx=0.5, fy=0.5)
# Fridge
design_bottom(A("fridge-organization-small-fridge-zones.jpg"),
              "Small Fridge? Try the Zones Method", f"{OUT}/pin-05.jpg", fx=0.42, fy=0.5)
design_top(alt("alt-fridge"),
           "5 Fridge Zones That Stop Waste", f"{OUT}/pin-06.jpg", fx=0.5, fy=0.45)
# Linen closet
design_bottom(A("linen-closet-folding-system-small-shelves.jpg"),
              "Fold Linens to Fit Small Shelves", f"{OUT}/pin-07.jpg", fx=0.55, fy=0.5)
design_top(alt("alt-linen"),
           "Sheet Sets Inside a Pillowcase", f"{OUT}/pin-08.jpg", fx=0.5, fy=0.5)
# Storage finds under $25 — two different crops of the hero (no spare generation slot)
design_bottom(A("small-kitchen-storage-finds-under-25.jpg"),
              "11 Kitchen Finds Under $25", f"{OUT}/pin-09.jpg", fx=0.22, fy=0.5)
design_top(A("small-kitchen-storage-finds-under-25.jpg"),
           "Small Kitchen Storage, Sorted for Less", f"{OUT}/pin-10.jpg", fx=0.82, fy=0.5)
print("done")
