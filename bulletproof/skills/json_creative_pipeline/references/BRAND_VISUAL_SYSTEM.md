# Brand Visual System v2 — [Your Company Name]

**The single source of truth for every visual asset we produce.**

Read this BEFORE generating any image. Every creative must match these specs.

---

## 1. Master Color Palette

### Primary Brand Colors

| Name | Hex | RGB | Usage |
|------|-----|-----|-------|
| PM Blue | `[your brand color]` | (25,137,250) | Primary accent. Buttons, highlights, subheadlines, key text |
| Pure Black | `#000000` | (0,0,0) | PM ad backgrounds, screenshot post backgrounds |
| Near-Black | `#0A0A0A` | (10,10,10) | IG carousel backgrounds, teaching content |
| White | `#FFFFFF` | (255,255,255) | Headlines, primary text |
| Welcome Bar | `#05050D` | (5,5,13) | Bottom CTA bars on welcome slides |

### Semantic Colors (Carousel Diagrams)

| Name | Hex | Usage |
|------|-----|-------|
| Green Fill | `#00C062` | TOF blocks, positive/go indicators |
| Green Label | `#14AC61` | TOF text labels |
| Yellow Fill | `#FCD300` | MOF blocks, caution/mid indicators |
| Yellow Label | `#ECCB25` | MOF text labels |
| Red Fill | `#D7310E` | BOF blocks, urgency/stop indicators |
| Red Label | `#CB1D1D` | BOF text labels |
| Dark Red | `#8A0707` | BOF secondary |

### Accent Colors

| Name | Hex | Usage |
|------|-----|-------|
| Pain Red | `#EF4444` | Pain-state visuals in ads |
| Success Green | `#22C55E` | Win-state visuals in ads |
| Badge Gray | `#676767` | Metallic badge texture |
| Dot Grid | `rgba(255,255,255,0.14)` | Subtle background pattern |
| Highlight Yellow | `rgb(255,225,30)` | Screenshot post highlights (multiply blend) |

### Hard Rules
- **NEVER use gold.** Gold = OTO1 (Self-Closing Clients). Never on PM or Boardroom content.
- **NEVER use navy or cyan.** The blue is `[your brand color]`. Not darker. Not lighter.
- **NEVER use pure black for carousel backgrounds.** Use `#0A0A0A`.
- **ALWAYS use pure black `#000000` for PM ads and screenshot posts.**

---

## 2. Typography

### Font: [your brand font] (Variable)

| File | Path |
|------|------|
| Upright | `/work/fonts/inter_tight/InterTight-Variable.ttf` |
| Italic | `/work/fonts/inter_tight/InterTight-Italic[wght].ttf` |
| Black (fixed) | `[skill-reference]` |

Weight axis: 100-900. Set via `font.set_variation_by_axes([weight])`.

### Weight Hierarchy

| Role | Weight | Style | Size (2x) |
|------|--------|-------|----|
| Headlines | 700 | Regular | 120-222px |
| Subheadlines | 600-700 | Regular | 60-90px |
| Body / Supporting | 400 | Regular | 52-80px |
| Captions / Labels | 400 | Italic | 48-52px |
| Small Labels | 400 | Regular | 32-44px |
| ExtraBold (screenshot posts) | 800 | Regular | 66px at 1x |

### Rules
- **NEVER use weight above 700** (except screenshot posts at 800).
- **Headlines are bold regular.** Never italic.
- Subtitles and captions: italic at 45% opacity.
- Letter spacing: -0.02em for tight headlines, normal for body.
- Transform: UPPERCASE for ad headlines, mixed case for teaching content.

---

## 3. Profile Picture Library

### Current Photos

| ID | File | Description | Use For |
|----|------|-------------|---------|
| `john_authority_01` | `/work/ad_creative_pack/v4/john_solo_test.jpg` | Professional headshot, direct eye contact | Carousel profile headers, teaching content, authority graphics |

### Selection Logic

| Content Type | Photo Rule |
|---|---|
| IG carousel (Type L) | `john_authority_01` for profile header on every slide |
| Teaching explainer | `john_authority_01` or AI-generated the founder |
| PM ad creative | AI-generated the founder using character defaults |
| Screenshot post | No photo ... logo + screenshot only |
| Quote card | No photo ... text only |
| YouTube thumbnail | `john_authority_01` or AI-generated |
| Data / metric graphic | No photo |

### Variety Rule
- Don't use the same real photo in 3 consecutive posts.
- Alternate between real photo and AI-generated for variety.

### Adding New Photos
1. Save to a permanent path (NOT `[internal reference]).
2. Name: `john_{style}_{##}.jpg` (styles: `authority`, `casual`, `action`, `lifestyle`, `speaking`)
3. Add entry to the table above.

---

## 4. Character Appearance Defaults (AI Generation)

When generating the founder as an AI character, use these locked defaults:

```json
{
  "character_defaults": {
    "identity": "Male, early 30s, athletic/fit build, well-groomed",
    "face": "Clean-shaven or light stubble, strong jawline, confident expression",
    "hair": "Short, dark brown, clean cut",
    "skin": "Light/medium complexion, warm undertones",
    "expression_default": "Calm confidence, slight knowing smile, direct eye contact",
    "build": "Athletic, lean-muscular, broad shoulders"
  },
  "clothing_defaults": {
    "primary": "Fitted black crew neck t-shirt",
    "secondary": "Dark fitted hoodie or premium athleisure",
    "accessories": "Clean modern watch (minimal, not flashy)",
    "shoes": "Clean sneakers or not visible"
  },
  "clothing_never": [
    "Ties", "Suits", "Dress shirts", "Corporate attire",
    "Blazers", "Briefcases", "Corporate badges"
  ]
}
```

### Expression Variants

| Mood | Expression | Use When |
|------|-----------|----------|
| Authority | Calm confidence, slight smile, direct eye contact | Teaching, explainers, carousels |
| Casual | Relaxed grin, approachable, slight head tilt | Lifestyle, behind-scenes |
| Intense | Focused, serious, slight lean forward | Pain-point ads, urgency content |
| Celebratory | Genuine smile, relaxed posture, open body language | Win posts, milestone graphics |

---

## 5. Environment Rules

### Default Workspace (90% of content)
- Clean home office, minimal desk setup
- MacBook/laptop, maybe external monitor
- Ring light or creator lighting in background
- YouTube/podcast-style background or clean minimal wall
- Subtle plant or minimal decor
- Natural light or warm artificial light
- **ALWAYS home/remote workspace. NEVER corporate office.**

### Lifestyle Settings (10%)
- Coffee shop with laptop
- Balcony or outdoor workspace
- Travel/airport lounge
- Modern apartment living space

### Environment NEVER List
- Cubicles, corporate offices, fluorescent lighting
- Conference rooms with big tables
- Skyscrapers as "workplace"
- Water coolers, corporate cafeterias
- Crowded co-working spaces

---

## 6. Layout Principles

1. **Minimalist.** Less is always more.
2. **Negative space.** 25%+ of canvas should be empty.
3. **One focal point.** Every image has ONE thing the eye goes to first.
4. **Text zone separation.** Text overlays get clean zone with no visual competition.
5. **Rule of thirds.** Center only for symmetry-dependent designs.
6. **Depth.** Shallow DOF (f/1.8-f/2.8) to separate subject from background.

### Composition Priority Order
Composition locks in early during diffusion generation. Specify in this order:
1. **Composition** ... what's in frame, where, camera position
2. **Lighting** ... direction, softness, contrast, temperature
3. **Style** ... rendering, medium, grading, texture

---

## 7. Logo Assets

| Asset | Path | Usage |
|-------|------|-------|
| PM Logo (cropped) | `/work/ad_creative_pack/v4/pm_logo_crop.png` | PM ad creatives |
| Boardroom Logo (dark bg) | `[skill-reference]` | Screenshot posts (screen blend) |
| Boardroom Logo (clean) | `[internal reference] | General use |
| Boardroom Logo (silver) | `[internal reference] | Metallic badge style |
| Dots Background | `[skill-reference]` | Screenshot posts |

---

## 8. Reverse-Engineering Workflow

When the founder drops an inspiration screenshot:

### Step 1: Analyze
- **Composition:** Layout grid, subject placement, negative space, focal point
- **Colors:** Extract hex codes, identify primary/accent/background
- **Typography:** Style, weight, size hierarchy, positioning, effects
- **Lighting:** Direction, intensity, color temperature, mood
- **Style:** Rendering approach (photo, 3D, illustration, graphic design)
- **Mood:** Overall emotional tone

### Step 2: JSON Breakdown
Convert analysis into the v2 JSON schema:
```json
{
  "inspiration_analysis": {
    "source": "description or filename",
    "composition": { "layout": "...", "focal_point": "...", "negative_space": "..." },
    "colors": { "primary": "#...", "accent": "#...", "background": "#..." },
    "typography": { "style": "...", "weight": "...", "hierarchy": "..." },
    "lighting": { "type": "...", "direction": "...", "mood": "..." },
    "style": { "rendering": "...", "medium": "..." },
    "mood": "..."
  }
}
```

### Step 3: Brand Mapping
Map each element to our brand equivalent:
- Their colors → our palette (Section 1)
- Their font → [your brand font] at matching weight
- Their layout → our composition rules (Section 6)
- Their lighting → our lighting defaults
- Their subject → our character defaults (Section 4)

### Step 4: Generate
Build a JSON blueprint using brand-mapped values. Generate via the pipeline.

### Step 5: Archive
Save useful patterns: composition approaches, text treatments, accent combos.

---

## 9. Global Exclusions (Apply to EVERY Creative)

```json
{
  "global_exclusions": [
    "Corporate office environments",
    "Ties, suits, dress shirts, blazers",
    "Cubicles, fluorescent lighting",
    "Gold accents or gold color scheme",
    "Sales call imagery (phones ringing, call centers, headsets)",
    "Briefcases, corporate badges, water coolers",
    "Stock photo watermarks",
    "Generic motivational quote aesthetics",
    "Pastel color palettes",
    "Overly busy or cluttered compositions",
    "Text shadows or outlines (except specified drop shadows)",
    "Navy blue or cyan (only [your brand color])",
    "Skyscrapers as workplace imagery",
    "Extra limbs, distorted faces, blurry elements"
  ]
}
```

---

## Quick Checklist (Before Sending Any Visual)

- [ ] Colors match palette (Section 1)?
- [ ] Font is [your brand font] at correct weight (Section 2)?
- [ ] Right photo / no photo per selection logic (Section 3)?
- [ ] Character matches defaults if AI-generated (Section 4)?
- [ ] Environment follows rules... no corporate (Section 5)?
- [ ] Layout is minimal with breathing room (Section 6)?
- [ ] Nothing from the exclusions list (Section 9)?
- [ ] Aspect ratio matches the platform target?
