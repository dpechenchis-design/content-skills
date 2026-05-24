# @bulletproof.the founder — Complete Carousel Design System

> Reverse-engineered from every carousel post (Oct 2025 – Apr 2026).
> All measurements at **2× canvas (2160×2700)**. Divide by 2 for export size.

---

## 1. GLOBAL FOUNDATIONS

### 1.1 Canvas
| Property | Value |
|----------|-------|
| Dimensions | 2160 × 2700 px |
| Aspect ratio | 4:5 (portrait) |
| Export size | 1080 × 1350 px |
| Padding | 5% = **108px** all sides |
| Max text width | 1944px |

### 1.2 Font: [your brand font] (Variable)
- Upright: `/work/fonts/inter_tight/InterTight-Variable.ttf`
- Italic: `/work/fonts/inter_tight/InterTight-Variable-Italic.ttf`
- Weight axis: 100–900, set via `font.set_variation_by_axes([weight])`

### 1.3 Color Palette

| Name | Hex | RGB | Usage |
|------|-----|-----|-------|
| Background | `#0A0A0A` | (10,10,10) | All content slides — near-black |
| White | `#FFFFFF` | (255,255,255) | Headlines, primary text |
| Dot Grid | `rgba(255,255,255,0.14)` | — | Subtle grid pattern, ~35/255 brightness |
| Green (fill) | `#00C062` | (0,192,98) | TOF blocks |
| Green (label) | `#14AC61` | (20,172,97) | TOF text labels |
| Yellow (fill) | `#FCD300` | (252,211,0) | MOF blocks |
| Yellow (label) | `#ECCB25` | (236,203,37) | MOF text labels |
| Red (fill) | `#D7310E` | (215,49,14) | BOF blocks |
| Red (label) | `#CB1D1D` | (203,29,29) | BOF text labels |
| Dark Red (fill) | `#8A0707` | (138,7,7) | BOF secondary |
| Badge gray | `#676767` | (103,103,103) | Metallic badge texture |
| Welcome bar | `#05050D` | (5,5,13) | Bottom CTA bar on welcome slides — near-black, NOT navy |

### 1.4 Dot Grid
- 60px center-to-center spacing at 2×
- ~4px dot diameter
- `rgba(255,255,255,0.14)`
- Present on ALL content slides (not photo covers)

### 1.5 Chevron ››
- ~64px font at 2×, `rgba(255,255,255,0.25)`
- Bottom-right, inside 5% padding
- Every slide except final CTA (which uses ↓ down chevron centered)

---

## 2. TYPOGRAPHY REFERENCE

| Role | Weight | Style | Size (2×) | Alpha |
|------|--------|-------|-----------|-------|
| Cover headline | 700 | Regular | 222px (auto-size down) | 100% |
| Cover handle | 400 | Regular | 62px | 45% (alpha 115) |
| Cover subtitle | 400 | Italic | 82px | 51% (alpha 130) |
| Content headline | 700 | Regular | 120-130px | 100% |
| Content subtitle | 400 | Reg/Italic | 52-60px | 45% |
| Caption | 400 | Italic | 48-52px | 45% |
| Colored labels | 700 | Regular | 46px | colored |
| Cell text | 600 | Regular | 28-32px | 100% |
| Row labels | 700 | Italic | 36px | 100% |
| CTA keyword | 700 | Regular | 160px+ | 100% |
| Welcome name | 700 | Italic | 90px | 100% |
| Month label | 400 | Regular | 44px | 55% |

**Headlines use 0 extra line spacing** — natural font leading only.
Cover headlines auto-size down from 222px to fit 1944px max width.

---

## 3. SLIDE TYPES (11 Templates)

### TYPE A: Photo Cover (Headline + Gradient)
First slide of edu/results carousels. Photo fills frame, text at bottom.

**Gradient:** transparent → solid black. Smoothstep from ~30% to ~68%.
**Text zone:** 62% to 85% from top.

| Element | Font | Size | Notes |
|---------|------|------|-------|
| Handle | 400 Regular | 62px | 45% white, centered, y≈62% |
| Line | — | 2px | 30% white, ~25% slide width, centered |
| Headline | 700 Regular | 222px auto | White, centered, auto-sized to fit |
| Subtitle | 400 Italic | 82px | 51% white |

### TYPE B: Testimonial / Results
Badge + headline + Circle post screenshot card + caption.

| Element | Font | Size | Notes |
|---------|------|------|-------|
| Badge | (PNG asset) | ~70px h | Metallic gray, centered, top 4% |
| Headline | 700 Regular | ~130px | White, centered, 2-3 lines |
| Screenshot | — | ~60% w | White card, rounded corners, drop shadow |
| Caption | 400 Italic | ~50px | 45% white, y≈93% |

### TYPE C: CTA Slide (Comment/DM)
Final slide. Badge + question + CTA instruction + down chevron.
Variant: may include 2×2 preview thumbnails.

### TYPE D: Screenshot Display
LEFT-ALIGNED text + red subtitle + annotated screenshot.

| Element | Font | Size | Notes |
|---------|------|------|-------|
| Headline | 700 Regular | ~120px | White, **LEFT-aligned** |
| Red subtitle | 700 Italic | ~60px | `#CB1D1D`, LEFT-aligned |
| Screenshot | — | 70-85% w | May have red circle annotation |

### TYPE E: Diagram / Graphic
Colored blocks (traffic light: green → yellow → red).
Blocks: rounded rects, ~180px h, ~16px radius, ~20px gap.

### TYPE F: Complex Table / Matrix
"Save this post" style. 6 cols × 3 rows (Type/Method/Subject).
Cells: rounded rects, color-coded, white text.

### TYPE G: Text-Only Hook
Bold statement, NO badge. Bridge/transition slide.
Hook: 700 Regular, 100-110px, centered. Subtitle: 400 Regular, ~52px, 45%.

### TYPE H: Photo + Milestone
Year-in-review. Month label (letter-spaced caps) + line + headline + subtitle over full photo.

### TYPE I: New Member Welcome
"WELCOME TO THE" (300 Italic) + badge + circular portrait (~900px ⌀) + name (700 Italic, 90px) + bottom CTA bar (`#05050D`).

### TYPE J: Member Grid Overview
5×2 grid of mini member cards. Cover for welcome carousels.

### TYPE K: Raw Photo
Pure photo, no text overlay. Lifestyle/event galleries.

### TYPE L: Profile Header Text Slide (April 2026 — NEW TEMPLATE)
the founder's new preferred carousel content slide. Personal brand feel with profile header on every slide. Text-heavy teaching slides with bold/regular weight hierarchy.

**Source:** Canva template — "Good Luck" carousel (April 3, 2026)

**Layout — Content Slides (slides 2–6):**

| Element | Font | Size (2×) | Position | Notes |
|---------|------|-----------|----------|-------|
| Profile pic | — | ~80px ⌀ | Top center, ~5% from top | Circular, the founder's headshot |
| Name | 700 Regular | ~42px | Right of pic | "the founder", white |
| Handle | 400 Regular | ~32px | Below name | "@bulletproof.the founder", ~50% white |
| Key statement | 700 Regular | ~80-90px | LEFT-aligned, 5% padding | The main point of the slide — BOLD |
| Supporting text | 400 Regular | ~80-90px | LEFT-aligned, 5% padding | Context/setup — regular weight |
| Chevron ›› | — | ~64px | Bottom-right | Semi-transparent, same as other slides |

**Key rules for Type L:**
- **Profile header on EVERY content slide** (not just the cover)
- **LEFT-aligned text** on content slides (NOT centered)
- **Bold/regular hierarchy within each slide:** The KEY statement is 700 weight, supporting text is 400 weight. This creates visual emphasis without color.
- **One idea per slide** — 2-3 text blocks max, generous vertical spacing
- **No badge** — uses personal profile header instead of Bulletproof Boardroom badge
- **No colored accents** — pure white text on near-black (#0A0A0A)
- **Dot grid background** on all content slides (same as other types)
- **Text vertically centered** in the available space below the profile header

**Layout — Gut Punch Slide (slide 4 pattern):**
- Minimal text: just 2 lines
- First line regular weight (setup), second line BOLD (punch)
- Maximum empty space below — let the statement breathe
- Example: "My client wasnt protecting his business." (400) → "He was shrinking it." (700)

**Layout — Closing Slide (final slide):**
- **CENTER-aligned** (switches from left-aligned on content slides)
- Top line is BOLD + larger (~100-110px) — the thesis statement
- Below lines are regular weight, ~80px
- NO ›› chevron (it's the final slide)
- Example: "You are the creator." (700, large) → "Stop creating walls." (400) → "Theres always more than enough." (400)

**Cover Slide (still Type A photo cover):**
- Same as existing Type A, but with profile pic + name + handle element above the headline
- Uses curly/smart quotes on headline: \u201cGood Luck\u201d
- Adds "(here's why)" below subtitle in parentheses

---

## 4. CAROUSEL PATTERNS

1. **Results/Testimonial:** A → B B B… → C
2. **Educational/Framework:** A → D → E F → G → C
3. **New Member Welcome:** J → I I I…
4. **Belief-Shift Teaching (NEW):** A(cover) → L L L… → L(closing centered)
4. **Year in Review:** A → H H H… → K
5. **Event Photo Dump:** A → K K K…

---

## 5. RULES

### DO
- [your brand font] for ALL text
- Backgrounds near-black (#0A0A0A)
- Traffic light colors semantically
- Headlines LARGE and BOLD (700 max)
- Natural leading (0 extra line-height)
- Center everything (except Type D)
- Dot grid on all content slides
- Subtitles at 45% opacity

### DON'T
- Pure #000000 as background
- Headlines italic (bold REGULAR only)
- Text shadows or outlines
- Pastel colors
- Filter or color-grade photos
- Weight above 700
- Badge on photo cover slides
- Center text on screenshot slides
