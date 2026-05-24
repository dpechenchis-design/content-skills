"""
Instagram Screenshot Post Generator
====================================
Creates the founder's signature IG screenshot post format:
- Bulletproof Boardroom logo (screen-blended from reference)
- Bold headline ([your brand font] ExtraBold)
- Screenshot with rounded corners + yellow highlights on key phrases
- "Read caption 👇" below

Usage:
    python generate_post.py \
        --screenshot /path/to/screenshot.jpg \
        --headline "Line One\nLine Two" \
        --highlights "Dude" "What.... The..... Fuck" \
        --output /path/to/output.png

All elements are 75% of full canvas width, centered vertically + horizontally.
Dots background is pinned to top of canvas. "Read caption" stays full size.
"""

import argparse
import sys
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

# Paths relative to skill assets
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(SKILL_DIR, 'assets')
DOTS_BG = os.path.join(ASSETS, 'dots_background.png')
LOGO_REF = os.path.join(ASSETS, 'logo_reference.jpg')
FONT_PATH = os.path.join(ASSETS, 'InterTight-Black.ttf')
EMOJI_FONT = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'

# Canvas specs
SCALE = 3  # Work at 3x, downscale to 1080x1920
W, H = 1080 * SCALE, 1920 * SCALE
BG = (0, 0, 0)  # Pure black — avoids gray band from BG/shadow contrast mismatch

# Layout proportions (75% of full size = "shrunk 25%")
SHRINK = 0.75
LOGO_BASE_W = 630  # px at 1x before shrink
HEADLINE_BASE_SZ = 88  # px at 1x before shrink
SS_BASE_RATIO = 0.86  # screenshot width as fraction of canvas before shrink
CORNER_RADIUS = 20  # px at 1x before shrink


def round_corners(img, r):
    m = Image.new('L', img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([(0, 0), img.size], radius=r, fill=255)
    o = Image.new('RGBA', img.size, (0, 0, 0, 0))
    o.paste(img.convert('RGBA'), mask=m)
    return o


def multiply_highlight(arr, region, color=(255, 225, 30)):
    """Apply multiply-blend yellow highlight over a region."""
    x1, y1, x2, y2 = region
    res = arr.copy()
    for i in range(3):
        res[y1:y2, x1:x2, i] = np.clip(
            arr[y1:y2, x1:x2, i].astype(float) * color[i] / 255, 0, 255
        ).astype(np.uint8)
    return res


def find_text_regions(img_arr, search_texts):
    """
    Find approximate bounding boxes for text in a screenshot.
    Returns list of (x1, y1, x2, y2) regions.
    
    This is a heuristic: finds rows with gray bubble backgrounds (chat messages)
    and looks for text-colored regions. For best results, manually specify regions
    or use OCR.
    """
    # For now, return empty - highlights should be specified manually or by the agent
    return []


def make_emoji(sz):
    """Render pointing-down emoji at given size."""
    f = ImageFont.truetype(EMOJI_FONT, 109)
    im = Image.new('RGBA', (200, 200), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), '\U0001F447', font=f, embedded_color=True)
    a = np.array(im)
    nz = np.where(a[:, :, 3] > 0)
    cropped = im.crop((nz[1].min(), nz[0].min(), nz[1].max() + 1, nz[0].max() + 1))
    return cropped.resize((sz, sz), Image.LANCZOS)


def screen_blend_logo(canvas_rgb, logo_w, lx, ly):
    """Screen-blend the Bulletproof Boardroom logo from reference image."""
    ref = np.array(Image.open(LOGO_REF)).astype(float)
    logo_src = ref[250:315, :]  # BULLETPROOF + gap + BOARDROOM rows
    
    boosted = np.clip(logo_src * 1.3, 0, 255)
    boosted[boosted < 40] = 0
    
    h, w = boosted.shape
    sf = logo_w / w
    th = int(h * sf)
    
    blend_img = Image.fromarray(boosted.astype(np.uint8), 'L').resize(
        (logo_w, th), Image.LANCZOS
    )
    blend_scaled = np.array(blend_img).astype(float)
    
    canvas_arr = np.array(canvas_rgb)
    region = canvas_arr[ly:ly + th, lx:lx + logo_w, :].astype(float)
    for c in range(3):
        base = region[:, :, c] / 255.0
        b = blend_scaled / 255.0
        result = 1.0 - (1.0 - base) * (1.0 - b)
        region[:, :, c] = (result * 255).clip(0, 255)
    canvas_arr[ly:ly + th, lx:lx + logo_w, :] = region.astype(np.uint8)
    
    return Image.fromarray(canvas_arr, 'RGB'), th


def generate_post(screenshot_path, headline_lines, highlight_regions=None, output_path='output.png'):
    """
    Generate the IG post.
    
    Args:
        screenshot_path: Path to screenshot image
        headline_lines: List of headline strings (one per line)
        highlight_regions: List of (x1, y1, x2, y2) tuples in ORIGINAL screenshot coords
                          to highlight in yellow
        output_path: Where to save the final 1080x1920 PNG
    """
    # Scaled sizes
    logo_w = int(LOGO_BASE_W * SCALE * SHRINK)
    headline_sz = int(HEADLINE_BASE_SZ * SCALE * SHRINK)
    ss_w_ratio = SS_BASE_RATIO * SHRINK
    corner_r = int(CORNER_RADIUS * SCALE * SHRINK)
    gap1 = int(20 * SCALE * SHRINK)  # logo → headline
    gap2 = int(20 * SCALE * SHRINK)  # headline → screenshot
    gap3 = int(40 * SCALE * SHRINK)  # screenshot → read caption

    # --- Calculate element sizes ---
    
    # Logo
    ref = np.array(Image.open(LOGO_REF)).astype(float)
    logo_src = ref[250:315, :]
    logo_sf = logo_w / logo_src.shape[1]
    logo_h = int(logo_src.shape[0] * logo_sf)

    # Headline
    fh = ImageFont.truetype(FONT_PATH, headline_sz)
    fh.set_variation_by_name('ExtraBold')
    temp_d = ImageDraw.Draw(Image.new('RGBA', (W, H), (0, 0, 0, 0)))
    headline_h = 0
    for ln in headline_lines:
        bb = temp_d.textbbox((0, 0), ln, font=fh)
        headline_h += int((bb[3] - bb[1]) * 1.35)

    # Screenshot
    ss = Image.open(screenshot_path).convert('RGBA')
    ss_arr = np.array(ss)
    
    # Apply highlights
    if highlight_regions:
        for region in highlight_regions:
            ss_arr = multiply_highlight(ss_arr, region)
    
    ss_img = Image.fromarray(ss_arr, 'RGBA')
    ss_tw = int(W * ss_w_ratio)
    ss_sc = ss_tw / ss_img.width
    ss_th = int(ss_img.height * ss_sc)

    # Read caption (full size, not shrunk)
    fb = ImageFont.truetype(FONT_PATH, 38 * SCALE)
    fb.set_variation_by_name('ExtraBold')
    bb = temp_d.textbbox((0, 0), "Read caption", font=fb)
    rc_h = bb[3] - bb[1]

    # --- Center vertically ---
    total_h = logo_h + gap1 + headline_h + gap2 + ss_th + gap3 + rc_h
    start_y = (H - total_h) // 2

    # --- Build canvas ---
    canvas = Image.new('RGBA', (W, H), (*BG, 255))
    
    # Dots background (pinned to top)
    dots = Image.open(DOTS_BG).convert('RGBA')
    sf = W / dots.width
    ds = dots.resize((W, int(dots.height * sf)), Image.LANCZOS)
    canvas.paste(ds, (0, 0), ds)
    canvas_rgb = canvas.convert('RGB')

    y = start_y

    # Logo (screen blend)
    lx = (W - logo_w) // 2
    canvas_rgb, actual_logo_h = screen_blend_logo(canvas_rgb, logo_w, lx, y)
    canvas = canvas_rgb.convert('RGBA')
    y += actual_logo_h + gap1

    # Headline
    d = ImageDraw.Draw(canvas)
    for ln in headline_lines:
        bb = d.textbbox((0, 0), ln, font=fh)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        d.text(((W - tw) // 2, y), ln, font=fh, fill=(255, 255, 255))
        y += int(th * 1.35)
    y += gap2

    # Screenshot (rounded corners + shadow)
    ss_img = ss_img.resize((ss_tw, ss_th), Image.LANCZOS)
    ss_img = round_corners(ss_img, corner_r)
    
    sh = Image.new('RGBA', (ss_tw + 20 * SCALE, ss_th + 20 * SCALE), (0, 0, 0, 0))
    sh2 = round_corners(Image.new('RGBA', (ss_tw, ss_th), (0, 0, 0, 40)), corner_r)
    sh.paste(sh2, (10 * SCALE, 10 * SCALE), sh2)
    sh = sh.filter(ImageFilter.GaussianBlur(8 * SCALE))
    
    sx = (W - ss_tw) // 2
    canvas.paste(sh, (sx - 10 * SCALE, y - 5 * SCALE), sh)
    canvas.paste(ss_img, (sx, y), ss_img)
    y += ss_th + gap3

    # Read caption + emoji (full size)
    em = make_emoji(42 * SCALE)
    d = ImageDraw.Draw(canvas)
    bb = d.textbbox((0, 0), "Read caption", font=fb)
    ttw, tth = bb[2] - bb[0], bb[3] - bb[1]
    tx = (W - (ttw + 14 * SCALE + 42 * SCALE)) // 2
    d.text((tx, y), "Read caption", font=fb, fill=(255, 255, 255))
    canvas.paste(em, (tx + ttw + 14 * SCALE, y + (tth - 42 * SCALE) // 2 + 2 * SCALE), em)

    # Final downscale to 1080x1920
    final = canvas.convert('RGB').resize((1080, 1920), Image.LANCZOS)
    final.save(output_path, quality=95)
    print(f"Saved: {output_path} (1080x1920)")
    return output_path


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate IG screenshot post')
    parser.add_argument('--screenshot', required=True, help='Path to screenshot image')
    parser.add_argument('--headline', required=True, help='Headline text (use \\n for line breaks)')
    parser.add_argument('--highlights', nargs='*', help='Highlight regions as x1,y1,x2,y2')
    parser.add_argument('--output', default='ig_post.png', help='Output path')
    
    args = parser.parse_args()
    
    headline_lines = args.headline.split('\\n')
    
    highlight_regions = None
    if args.highlights:
        highlight_regions = []
        for h in args.highlights:
            coords = tuple(int(x) for x in h.split(','))
            highlight_regions.append(coords)
    
    generate_post(args.screenshot, headline_lines, highlight_regions, args.output)
