---
name: ig_screenshot_post
description: "Use when the founder sends a screenshot (client win, DM reaction, testimonial) and wants his signature IG screenshot post. DO NOT trigger for carousel posts (use ig_carousel_style), non-screenshot IG content, or screenshots meant for other platforms."
---

# Instagram Screenshot Post Generator

## ⛔ MANDATORY RULE — NO CODE RENDERING (April 2026)

**NEVER render images from Python/Pillow/code. ALWAYS use the image generator (`coworker_text2im`).**
No exceptions. Use the style specs below to write accurate prompts, not to build renderers.

---

## When to Use
the founder sends a screenshot (client DM, win, reaction, testimonial) and wants an Instagram post image + caption. This is his signature "tease" post format for Boardroom content.

## Workflow

### 1. Receive Screenshot
- Download the screenshot the founder sends
- Note the image dimensions (needed for highlight coordinates)

### 2. Identify Highlights
- Read the screenshot and identify the most noteworthy/attention-grabbing phrases
- These get yellow multiply-blend highlights (like a highlighter pen)
- Find the pixel coordinates of each phrase in the ORIGINAL screenshot
- Coordinates are (x1, y1, x2, y2) bounding boxes

### 3. Write Headline
- 1-2 lines, punchy, teasing — makes people want to read the caption
- Use ellipsis (...) to create curiosity
- Examples: "Showed a Client What / I've Been Building...", "This Client's Reaction / Says It All..."
- Font: [your brand font] ExtraBold, scaled to fit

### 4. Generate Image
```python
# Use the template script:
from skills.ig_screenshot_post.scripts.generate_post import generate_post

generate_post(
    screenshot_path='/path/to/screenshot.jpg',
    headline_lines=["Line One", "Line Two"],
    highlight_regions=[(x1, y1, x2, y2), ...],  # coords in ORIGINAL screenshot
    output_path='[internal reference]
)
```

Or via CLI:
```bash
uv run python skills/ig_screenshot_post/scripts/generate_post.py \
    --screenshot /path/to/screenshot.jpg \
    --headline "Line One\nLine Two" \
    --highlights "185,542,335,600" "185,662,625,726" \
    --output [internal reference]
```

### 5. Write Caption
- Buzz-building tease style — short sentences, ellipsis, the founder's voice
- Themes: speed, power, exclusivity ("only for Boardroom clients")
- End with a hook or CTA
- Keep it authentic to how the founder talks

### 6. Send to the founder
- Upload image to Slack
- Share caption text
- Wait for approval/tweaks

## Design Specs (Locked In)

### Canvas
- 1080 × 1920 px (IG story/post ratio)
- Background: pure black `(0, 0, 0)`
- Dots pattern: pinned to top of canvas (never moves)

### Layout (all elements 75% of full size, centered H+V)
- **Logo**: Bulletproof Boardroom, screen-blended from reference image, ~472px wide at 1x
- **Gap**: 15px between logo and headline
- **Headline**: [your brand font] ExtraBold, ~66px at 1x, white, centered, 1.35x line height
- **Gap**: 15px between headline and screenshot
- **Screenshot**: ~64.5% canvas width, 15px rounded corners, subtle drop shadow
- **Gap**: 30px between screenshot and read caption
- **"Read caption 👇"**: [your brand font] ExtraBold, 38px at 1x (NOT shrunk), white, centered

### Highlights
- Yellow multiply blend: `(255, 225, 30)`
- Applied at original screenshot resolution before scaling
- Like a physical highlighter — text stays readable underneath

### Technical
- Built at 3x resolution (3240×5760), downscaled to 1080×1920 with LANCZOS
- Logo uses screen blend from reference image (avoids JPG extraction artifacts)
- Screenshot has rounded corners + gaussian blur shadow

## Assets (in `assets/` folder)
- `dots_background.png` — the founder's signature dots pattern overlay
- `logo_reference.jpg` — Bulletproof Boardroom logo on dark bg (for screen blend extraction)
- `InterTight-Black.ttf` — Variable font file (use ExtraBold variation)

## Key Learnings
1. **Never extract logo from white-bg JPG** — anti-aliasing artifacts are impossible to fully remove at small sizes. Always use the reference image (logo already on dark bg) with screen blend.
2. **Multiply blend for highlights** — mimics Photoshop's hard light/multiply so text stays readable under the yellow highlight.
3. **3x supersampling** — work at 3x canvas size and downscale for crisp text and clean edges.
4. **Dots background stays fixed** — always pinned to top of canvas regardless of content position.
5. **"Read caption" is full size** — everything else shrinks 25% but this text stays at base size.
6. **Use pure black BG `(0,0,0)`** — `(10,10,12)` near-black causes a visible gray band where shadow compositing paints some areas to `(0,0,0)` and the BG color shows through in others. Pure black eliminates the contrast mismatch.
7. **Headline line height is 1.35x, not 1.5x** — 1.5x looked too spacious. the founder flagged it; 1.35x is the correct spacing.
8. **Belt + suspenders on bottom fill** — after rendering, black out everything 30px below last content row to catch any stray non-black pixels from shadow bleed or compositing artifacts.

## Caption Style Guide
- Short punchy sentences
- Liberal use of ellipsis (...)
- Tease what's happening without fully revealing
- Mention speed/power/exclusivity
- Reference "Boardroom clients" or "my guys"
- End with engagement hook
- Never sound salesy — sound like journal entry / behind-the-scenes peek


## Delivery Message Rule (Hardcoded April 9, 2026)

When sharing any deliverable with the founder via Slack, the Slack message MUST include a gray context block at the bottom. COMPOSITION ORDER: Build the context block FIRST (✅ prefix per action), then compose the main body, then arrange as [body, context]. This is Rule 0 + Rule 1 in company/SKILL.md. This reminder exists here because complex builds cause rule drift by send time.
