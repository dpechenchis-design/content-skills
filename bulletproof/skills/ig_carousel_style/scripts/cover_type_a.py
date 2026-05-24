#!/usr/bin/env python3
"""Cover slide v12 — Auto-sized text to fill 5% padding boundary.

Rules:
- 5% padding on all sides = 108px at 2160px
- Headline auto-sized so widest line maxes out at padding boundary
- Subtitle scaled proportionally
- All other spacing rules from v11 maintained
"""

from PIL import Image, ImageDraw, ImageFont
import os

W, H = 2160, 2700
PAD = int(W * 0.05)  # 108px
MAX_TEXT_W = W - PAD * 2  # 1944px usable width

PHOTO = "[internal reference]
FONT_REG = "/work/fonts/inter_tight/InterTight-Variable.ttf"
FONT_ITA = "/work/fonts/inter_tight/InterTight-Variable-Italic.ttf"
OUT = "/work/carousel_output_v12"
BG = (18, 18, 18)
GREEN = (46, 204, 113)

_fc = {}
def font(size, weight=400, italic=False):
    key = (size, weight, italic)
    if key not in _fc:
        f = ImageFont.truetype(FONT_ITA if italic else FONT_REG, size)
        f.set_variation_by_axes([weight])
        _fc[key] = f
    return _fc[key]

def tw(text, fnt):
    bb = fnt.getbbox(text)
    return bb[2] - bb[0]

def th(text, fnt):
    bb = fnt.getbbox(text)
    return bb[3] - bb[1]

def alpha_text(img, xy, text, fnt, fill):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).text(xy, text, font=fnt, fill=fill)
    return Image.alpha_composite(img, ov)

def alpha_line(img, xy, fill, width=2):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).line(xy, fill=fill, width=width)
    return Image.alpha_composite(img, ov)


# ── Auto-size headline ──────────────────────────────────────────────
# Lines for headline (manual breaks like the founder does)
headline_lines = [
    "5 Worksheets That",
    "Took Me from",
    "$30K to $127K/mo",  # "$127K/mo" will be green italic
]

# Find the font size where the widest line fills MAX_TEXT_W
def measure_widest(lines, size, weight=700):
    """Get the widest line width at given font size."""
    fnt = font(size, weight, False)
    return max(tw(line, fnt) for line in lines)

# Binary search for optimal headline size
lo, hi = 100, 300
while hi - lo > 1:
    mid = (lo + hi) // 2
    w = measure_widest(headline_lines, mid)
    if w <= MAX_TEXT_W:
        lo = mid
    else:
        hi = mid

HL_SIZE = lo
print(f"Headline size: {HL_SIZE}px (widest line = {measure_widest(headline_lines, HL_SIZE)}px / {MAX_TEXT_W}px max)")

# Subtitle — proportional to headline (~35-38% of headline size)
SUB_SIZE = int(HL_SIZE * 0.37)
sub_text = "And it only takes 5 minutes per week..."
# Make sure subtitle fits within padding too
sub_fnt = font(SUB_SIZE, 400, True)
while tw(sub_text, sub_fnt) > MAX_TEXT_W and SUB_SIZE > 30:
    SUB_SIZE -= 1
    _fc.pop((SUB_SIZE + 1, 400, True), None)
    sub_fnt = font(SUB_SIZE, 400, True)
print(f"Subtitle size: {SUB_SIZE}px")

# Handle size — ~30% of headline
HANDLE_SIZE = int(HL_SIZE * 0.28)
print(f"Handle size: {HANDLE_SIZE}px")


# ── Build cover ─────────────────────────────────────────────────────
img = Image.new("RGBA", (W, H), (*BG, 255))

# Photo — fills entire slide
photo = Image.open(PHOTO).convert("RGBA")
scale = max(W / photo.width, H / photo.height) * 1.15
pw, ph = int(photo.width * scale), int(photo.height * scale)
photo = photo.resize((pw, ph), Image.LANCZOS)
img.paste(photo, ((W - pw) // 2, -int(ph * 0.08)))

# Gradient
grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for y in range(int(H * 0.30), H):
    if y < H * 0.68:
        ratio = (y - H * 0.30) / (H * 0.38)
        a = int(ratio * 255)
    else:
        a = 255
    gd.line([(0, y), (W, y)], fill=(*BG, a))
img = Image.alpha_composite(img, grad)

# ── Calculate vertical layout from bottom up ────────────────────────
# Work from bottom: chevron → subtitle → headline → line → handle
# All respecting 5% padding from bottom edge too

bottom_pad = PAD  # 108px from bottom
chevron_h = 64
chevron_bottom = H - bottom_pad
chevron_top = chevron_bottom - chevron_h

# Subtitle
sub_fnt = font(SUB_SIZE, 400, True)
sub_h = th(sub_text, sub_fnt)
sub_gap = 24  # gap between subtitle and chevron area
sub_y = chevron_top - sub_h - sub_gap

# Headline — build from bottom line up
hl_font_r = font(HL_SIZE, 700, False)
hl_font_i = font(HL_SIZE, 700, True)
line_h = th("Tg$", hl_font_r)  # representative line height
line_gap = 0  # Zero extra gap — natural font leading only, like the founder's actual covers
hl_gap = 20  # gap between headline and subtitle

# Total headline height
total_hl_h = len(headline_lines) * line_h + (len(headline_lines) - 1) * line_gap
hl_start_y = sub_y - hl_gap - total_hl_h

# Thin line
thin_line_y = hl_start_y - 24

# Handle
handle_fnt = font(HANDLE_SIZE, 400, False)  # Regular, NOT italic
handle_text = "@bulletproof.the founder"
handle_h = th(handle_text, handle_fnt)
handle_y = thin_line_y - handle_h - 12

print(f"Layout: handle={handle_y}, line={thin_line_y}, hl={hl_start_y}-{sub_y-hl_gap}, sub={sub_y}, chev={chevron_top}")

# ── Draw elements ───────────────────────────────────────────────────

# @handle
hw = tw(handle_text, handle_fnt)
img = alpha_text(img, ((W - hw) // 2, handle_y), handle_text, handle_fnt, (255, 255, 255, 115))

# Thin line
line_w = int(W * 0.35)
lx = (W - line_w) // 2
img = alpha_line(img, [(lx, thin_line_y), (lx + line_w, thin_line_y)], (255, 255, 255, 60), width=2)

# Headline lines
y = hl_start_y
for i, line_text in enumerate(headline_lines):
    if i == 2:  # Last line: "$30K to" regular + "$127K/mo" green italic
        part1 = "$30K to "
        part2 = "$127K/mo"
        w1 = tw(part1, hl_font_r)
        w2 = tw(part2, hl_font_i)
        total = w1 + w2
        x = (W - total) // 2
        d = ImageDraw.Draw(img)
        d.text((x, y), part1, font=hl_font_r, fill=(255, 255, 255))
        d.text((x + w1, y), part2, font=hl_font_i, fill=GREEN)
    else:
        lw = tw(line_text, hl_font_r)
        x = (W - lw) // 2
        d = ImageDraw.Draw(img)
        d.text((x, y), line_text, font=hl_font_r, fill=(255, 255, 255))
    y += line_h + line_gap

# Subtitle
sw = tw(sub_text, sub_fnt)
img = alpha_text(img, ((W - sw) // 2, sub_y), sub_text, sub_fnt, (255, 255, 255, 130))

# Chevron >>
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
cx = W - PAD - 40
cy = chevron_top + 10
od.line([(cx, cy), (cx + 28, cy + 32), (cx, cy + 64)], fill=(255, 255, 255, 50), width=10)
od.line([(cx + 36, cy), (cx + 64, cy + 32), (cx + 36, cy + 64)], fill=(255, 255, 255, 50), width=10)
img = Image.alpha_composite(img, ov)

# Save
os.makedirs(OUT, exist_ok=True)
img.convert("RGB").save(f"{OUT}/slide_1.png", "PNG")
print(f"\nSaved to {OUT}/slide_1.png")
print(f"Padding: {PAD}px (5% of {W})")
print(f"Max text width: {MAX_TEXT_W}px")
