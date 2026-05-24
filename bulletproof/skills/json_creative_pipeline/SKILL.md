---
name: json_creative_pipeline
description: "Use when generating any image ad creative, carousel graphic, social visual, or thumbnail through JSON code. DO NOT trigger for text-only content, video creation (use remotion_video), or non-visual design tasks."
---

# JSON Creative Pipeline v2

**Origin:** the founder's directive (April 4, 2026). Upgraded April 8, 2026 with research from MetricsMule, Dev.to, TeaBot, ImagineArt, Glen E Grant, Neolemon, and Ruben Stom.

**Principle:** Fix the CODE, not the image. JSON is easier to debug than re-prompting from scratch.

---

## When to Use

- Creating any image (ad, carousel, social, thumbnail, graphic)
- Generating visuals for Propaganda Machine campaigns
- Building IG content, carousel slides, ad mockups
- Reverse-engineering an inspiration image
- Any time the founder says "make me a creative" or "generate an image"

**Read first:**
- `references/BRAND_VISUAL_SYSTEM.md` — Colors, typography, photo library, character defaults, environment rules
- `references/TEMPLATES.md` — Pre-built JSON templates for every content type

**Related skills:**
- `propaganda_machine` — Angles, avatars, styles, naming conventions
- `ig_carousel_style` — Carousel-specific design specs
- `ig_screenshot_post` — Screenshot post generator
- `[member-id]` — Ad copy, headlines, the founder's voice
- `general_tools` — `coworker_text2im` for image generation

---

## The 5-Step Pipeline

### Step 1: Ideation
Generate 5-10 ideas based on the creative brief. Each idea = one sentence with the concept + angle + visual style.

If the founder already has an idea, skip to Step 2.

### Step 2: Detailed Description
Pick ONE idea. Write an extremely detailed natural language description covering:
- Exact visual style and rendering approach
- Scene/setting with specific environmental details
- Subject(s) — appearance, position, expression, clothing, action
- Props and objects
- Text overlays — exact copy, positioning, styling
- Camera — angle, lens, distance, DOF
- Lighting — direction, type, color temperature, contrast
- Composition — focal point, rule of thirds, negative space, depth
- Mood and atmosphere

This description should be so detailed that anyone reading it could visualize the exact image.

### Step 3: JSON Blueprint
Convert the description into structured JSON using the v2 schema below. Every visual element becomes a precise, editable property.

**Always start from a template** (see `references/TEMPLATES.md`) and customize.

### Step 4: Flatten + Generate
Convert JSON to a generation prompt using the 6-component prompt structure. Feed to `coworker_text2im`.

### Step 5: Fix Protocol
If the image has issues:
1. **NEVER re-prompt from scratch**
2. Identify which JSON property is wrong
3. Fix the JSON (surgical edit)
4. Re-flatten the fixed JSON
5. Regenerate

---

## JSON Schema v2

The v2 schema adds camera, lighting detail, constraints, and quality control over v1.

```json
{
  "$schema": "bulletproof_creative_v2",

  "meta": {
    "id": "IMG-001",
    "name": "Descriptive Name",
    "template": "pm_ad_creative",
    "angle_id": "P01",
    "angle_name": "Babysitting Sales Team",
    "avatar_id": "C066",
    "format": "static_image",
    "aspect_ratio": "4:5"
  },

  "canvas": {
    "width": 1080,
    "height": 1350,
    "background": {
      "type": "scene|solid|gradient",
      "color": "#000000",
      "gradient": null,
      "description": "Scene-rendered background (defined in scene object)"
    },
    "overlay": {
      "dot_grid": false,
      "dot_color": "rgba(255,255,255,0.14)",
      "dot_spacing": 30
    }
  },

  "style": {
    "style_id": "3D01",
    "style_name": "Pixar/Disney",
    "rendering": "Warm 3D Pixar-quality animation, soft studio lighting, slightly stylized proportions, expressive features, smooth textures, subsurface scattering on skin",
    "color_palette": {
      "primary_bg": "#000000",
      "accent": "[your brand color]",
      "text_primary": "#FFFFFF",
      "text_accent": "[your brand color]",
      "pain_color": "#EF4444",
      "success_color": "#22C55E"
    },
    "mood": "aspirational, clean, arrived"
  },

  "scene": {
    "setting": "Modern minimalist home office",
    "environment_details": [
      "Clean desk with MacBook, external monitor",
      "YouTube/podcast-style background setup",
      "Good natural lighting or creator lighting setup",
      "Subtle plant or minimal decor"
    ],
    "time_of_day": "morning golden hour",
    "weather": "clear",
    "atmosphere": "peaceful, successful, freedom"
  },

  "camera": {
    "angle": "slightly below eye level, looking up at subject (power position)",
    "shot_type": "medium close-up",
    "lens": "85mm equivalent",
    "distance": "medium",
    "depth_of_field": "f/2.8, subject sharp, background beautifully blurred",
    "focus": "sharp on subject's face",
    "movement": "static"
  },

  "lighting": {
    "type": "three-point studio",
    "key_light": {
      "direction": "upper right, 45 degrees",
      "intensity": "bright",
      "quality": "soft, diffused",
      "temperature": "warm"
    },
    "fill_light": {
      "direction": "left",
      "intensity": "low",
      "quality": "ambient",
      "temperature": "cool blue"
    },
    "rim_light": {
      "direction": "behind subject",
      "intensity": "subtle",
      "quality": "hard edge",
      "temperature": "neutral"
    },
    "contrast": "medium-high",
    "overall_mood": "warm, inviting, premium"
  },

  "subjects": [
    {
      "id": "subject_01",
      "type": "person",
      "description": "Male coach, early 30s, athletic build, well-groomed",
      "position": {
        "x": "center",
        "y": "center-bottom third",
        "scale": "0.6 of frame height"
      },
      "pose": "Leaned back in chair, one arm on armrest, completely relaxed",
      "expression": "Calm confidence, slight knowing smile, direct eye contact",
      "clothing": "Fitted black crew neck t-shirt, clean modern watch",
      "skin_lighting": "Warm golden light catching face, slight shadow on right side",
      "focus_priority": "primary"
    }
  ],

  "props": [
    {
      "id": "prop_01",
      "type": "laptop",
      "description": "MacBook Pro, screen showing clean dashboard with green metrics",
      "position": "center-left on desk, slightly out of focus"
    }
  ],

  "text_overlays": [
    {
      "id": "headline",
      "content": "HEADLINE TEXT HERE",
      "position": {
        "vertical": "top 15%",
        "horizontal": "center"
      },
      "typography": {
        "font": "[your brand font]",
        "weight": 700,
        "size": "48px",
        "color": "#FFFFFF",
        "transform": "uppercase",
        "letter_spacing": "-0.02em",
        "alignment": "center"
      },
      "effects": {
        "drop_shadow": "0 2px 8px rgba(0,0,0,0.5)",
        "background_box": null
      }
    }
  ],

  "brand_elements": {
    "logo": { "show": false, "position": null, "variant": null },
    "badge": { "show": false },
    "handle": { "show": false, "text": "@bulletproof.the founder" },
    "chevron": { "show": false }
  },

  "composition": {
    "focal_point": "Subject's face and confident expression",
    "layout": "Text in top quarter, subject center and bottom two-thirds",
    "rule_of_thirds": "Subject centered, eyes at top-third horizontal",
    "negative_space": "Top 25% reserved for text overlays",
    "visual_flow": "Headline → subheadline → subject face → props",
    "balance": "Slight asymmetry"
  },

  "constraints": {
    "avoid_elements": [
      "corporate environments", "ties", "suits", "gold accents",
      "sales call imagery", "extra limbs", "distorted faces",
      "navy blue", "cyan", "pastel colors"
    ],
    "required_elements": [],
    "notes": ""
  }
}
```

---

## 6-Component Prompt Structure

When flattening JSON to a generation prompt, use this order. Composition comes FIRST because diffusion models lock in layout early.

### Order:
1. **Composition + Camera** — What's in frame, where, camera angle/lens/DOF
2. **Subject + Action** — Who/what, pose, expression, clothing, appearance
3. **Environment + Scene** — Setting, time of day, weather, atmosphere
4. **Lighting** — Type, direction, quality, temperature, contrast, mood
5. **Style + Rendering** — Visual approach, medium, color grading, texture
6. **Details + Constraints** — Props, text overlays, brand elements, avoid list

### Prompt Template v2:

```
[COMPOSITION]: {composition.layout}. Camera: {camera.shot_type}, {camera.lens}, {camera.angle}. DOF: {camera.depth_of_field}. {canvas.width}x{canvas.height}, {meta.aspect_ratio}.

[SUBJECT]: {subjects[0].description}. {subjects[0].pose}. {subjects[0].expression}. Wearing {subjects[0].clothing}. {subjects[0].skin_lighting}.

[ENVIRONMENT]: {scene.setting}. {scene.environment_details joined}. {scene.time_of_day}. {scene.atmosphere}.

[LIGHTING]: {lighting.type}. Key: {lighting.key_light details}. Fill: {lighting.fill_light details}. Rim: {lighting.rim_light details}. Contrast: {lighting.contrast}. Mood: {lighting.overall_mood}.

[STYLE]: {style.rendering}. Palette: {style.color_palette summary}. Mood: {style.mood}.

[DETAILS]: Props: {props mapped}. Text: {text_overlays mapped}. Avoid: {constraints.avoid_elements joined}.
```

---

## Fix Protocol v2

### Quick Reference Table

| Issue | Fix Property | Example Fix |
|-------|-------------|-------------|
| **Composition** | | |
| Subject too small | `subjects[n].position.scale` | "0.6" → "0.75" |
| Wrong placement | `subjects[n].position.x/y` | "center" → "right third" |
| Composition off | `composition.layout` | Rewrite layout description |
| Bad camera angle | `camera.angle` | "eye level" → "slightly below" |
| **Lighting** | | |
| Too dark | `lighting.key_light.intensity` | "subtle" → "bright" |
| Wrong mood | `lighting.overall_mood` + `lighting.contrast` | Adjust both |
| Flat lighting | `lighting.rim_light` | Add rim light or increase contrast |
| Wrong temperature | `lighting.key_light.temperature` | "cool" → "warm" |
| **Subject** | | |
| Wrong expression | `subjects[n].expression` | More specific description |
| Wrong clothing | `subjects[n].clothing` | Be more specific |
| Wrong pose | `subjects[n].pose` | Rewrite with more detail |
| **Scene** | | |
| Cluttered | `scene.environment_details` | Remove items, simplify |
| Wrong setting | `scene.setting` | Rewrite entirely |
| Wrong time | `scene.time_of_day` | "night" → "morning golden hour" |
| **Text** | | |
| Text too small | `text_overlays[n].typography.size` | "48px" → "64px" |
| Wrong color | `text_overlays[n].typography.color` | "#FFFFFF" → "[your brand color]" |
| Unreadable | `text_overlays[n].effects` | Add drop_shadow or background_box |
| **Style** | | |
| Wrong style | `style.rendering` | Rewrite rendering approach |
| Wrong colors | `style.color_palette` | Update hex codes |
| Wrong mood | `style.mood` | "corporate" → "aspirational, freedom" |
| **Camera** | | |
| Too wide | `camera.shot_type` + `camera.lens` | "wide, 24mm" → "close-up, 85mm" |
| Bad DOF | `camera.depth_of_field` | "f/8 deep" → "f/2.0 shallow" |

### Fix Flow:
1. Identify what's wrong (use the categories above)
2. Find the JSON property
3. Edit ONLY that property (don't touch anything else)
4. Re-flatten to prompt
5. Regenerate

### Escalation Protocol
If 2 fixes don't solve it:
- Re-read the original description (Step 2)
- Check if the description itself is the problem
- If so, rewrite the description, rebuild the JSON, and start fresh
- This is rare (< 5% of cases)

---

## Brand Defaults (Auto-applied to Every Creative)

These are baked into every creative. See `references/BRAND_VISUAL_SYSTEM.md` for full details.

- **Blue accent**: `[your brand color]` (not navy, not cyan, not teal)
- **Dark backgrounds**: `#000000` (PM ads) or `#0A0A0A` (carousels)
- **Font**: [your brand font] for all text
- **No gold**: Gold is OTO1 only
- **No corporate**: No ties, suits, offices, cubicles
- **No sales calls**: No phones ringing, headsets, call centers
- **Character**: Early 30s male, athletic, fitted black t-shirt, home office
- **Logo**: "Propaganda Machine" with target for O (only if needed)

---

## Character Consistency — the founder's AI Avatar Clone System

> **Master reference:** `references/john_avatar_library/JOHN_AVATAR_PROFILE.md`
> Built from 746 scraped Instagram images (Apr 2025 – Apr 2026), with 18 hand-curated core references.

### How to Generate the founder's Likeness

1. **Read the avatar profile first:** `references/john_avatar_library/JOHN_AVATAR_PROFILE.md`
2. **Pick 1-3 core reference images** from `references/john_avatar_library/core_references/` that match the desired output (setting, outfit, angle)
3. **Pass them as `image_paths`** in `coworker_text2im` for image-guided generation
4. **Always include the identity lock** in EVERY prompt — even with reference images:

```
Shaved head with subtle micro scalp pigmentation (matte texture like a fresh 0.5mm
buzz cut, defined natural hairline — NOT shiny bald). Light skin, blue-green eyes,
thick black rectangular glasses frames, light salt-and-pepper stubble/goatee,
athletic/muscular build (6'0", 180 lbs), strong jawline. Chain necklace, Audemars
Piguet Royal Oak Offshore "Panda" chronograph on left wrist (stainless steel
octagonal case, white dial, dark leather strap), black ring on right hand.
```

### Reference Image Selection Guide

| Desired Output | Use These Core References |
|---------------|--------------------------|
| Podcast/studio shot | `studio_black_tshirt_apr26`, `studio_be_tshirt_may25`, `studio_pencil_apr26` |
| Authority/teaching | `studio_blazer_mar26`, `studio_tedi_shirt_oct25`, `outdoor_be_tshirt_aug25` |
| Lifestyle/casual | `terrace_be_tshirt_jul25`, `golf_be_hat_selfie_jul25`, `michigan_selfie_dec25` |
| Meeting/boardroom | `boardroom_meeting_jul25` |
| Car/on-the-go | `car_sunglasses_profile_sep25`, `garage_black_tshirt_jun25` |
| Full body/beach | `beach_family_aug25` |
| With BE hat | `studio_be_hat_longsleeve_feb26`, `golf_be_hat_selfie_jul25` |

### Identity-Preserving Prompt Technique (from @nicola.ai)

Key realism signals that prevent the "AI look":
- **Skin texture** — "photorealistic skin with visible pores" — prevents plastic/CGI
- **Stubble specificity** — "light salt-and-pepper stubble" — not just "facial hair"
- **Expression precision** — "calm confidence with slight knowing smile" > "smiling"
- **Real-world lighting** — name a known setup ("Joe Rogan podcast lighting", "TED stage backlight")
- **Tight framing** — chest-up preserves face detail; wide shots risk distortion
- **Camera reference** — "Shot on Sony A7IV, 85mm f/1.4" anchors photorealism

See `references/AI_AVATAR_CLONE_TECHNIQUE.md` for the full technique breakdown.

### Cross-Image Consistency
- Always reference the same character description (copy from JSON, don't paraphrase)
- Lock hair, build, skin tone, and clothing across all images in a set
- Only change: pose, expression, camera angle, scene
- For carousel sets: generate all slides in one session to maintain visual coherence

### Deep Library (746 images)
When core references aren't enough, the full library at `references/john_avatar_library/` contains:
- 277 direct Instagram images (`img_YYYYMMDD_*.jpg`)
- 469 video thumbnail frames (`vid_thumb_YYYYMMDD_*.jpg`) — ~85% show the founder in studio
- Manifest with metadata: `references/john_avatar_library/manifest.json`

---

## Video Generation JSON (Future Support)

For video shorts/reels (using `text_to_video`), extend the schema with:

```json
{
  "$schema": "bulletproof_video_v1",
  "meta": {
    "format": "short_video",
    "duration": "8-16 seconds",
    "frame_rate": "24fps"
  },
  "shot": {
    "composition": "[Static or moving frame description]",
    "camera_motion": "[Static | slow dolly in | slow pan right | etc.]",
    "film_grain": "subtle"
  },
  "subject": {
    "description": "[Character description from brand defaults]",
    "wardrobe": "Fitted black crew neck t-shirt, clean modern watch",
    "action": "[What the subject does during the clip]"
  },
  "scene": {
    "location": "[Setting]",
    "time_of_day": "[Time]",
    "environment": "[Details]",
    "visual_details": "[Textures, elements, atmosphere]"
  },
  "cinematography": {
    "lighting": "[Lighting setup]",
    "tone": "[Warm, cool, dramatic]",
    "color_palette": ["#000000", "[your brand color]", "#FFFFFF"]
  },
  "audio": {
    "ambient": "[Background sound]",
    "music_mood": "[If any]",
    "dialogue": "[If any]"
  }
}
```

Use the same 6-component flatten order. For multi-scene sequences, create separate JSON objects per scene with shared character descriptions.

---

## Reverse-Engineering Pipeline (Image → JSON → Brand Remix)

When the founder drops an inspiration image:

1. **Analyze** — Break down composition, colors, typography, lighting, style, mood
2. **JSON breakdown** — Convert analysis into our v2 schema format
3. **Brand map** — Replace their values with our brand equivalents:
   - Colors → our palette from brand system
   - Font → [your brand font] at matching weight
   - Environment → our workspace rules
   - Subject → our character defaults
   - Lighting → our lighting presets
4. **Generate** — Build new JSON, flatten, generate via `coworker_text2im`
5. **Archive** — Note useful patterns for future reference

Full workflow documented in `references/BRAND_VISUAL_SYSTEM.md` Section 8.

---

## Style Quick Reference

| ID | Style | Best For |
|----|-------|----------|
| 3D01 | Pixar/Disney | Warm, approachable, scroll-stopping |
| PR01 | Lifestyle Photo | Aspirational outcomes |
| PR03 | Documentary/Candid | Raw, authentic feel |
| IL01 | Comic Book | Bold, attention-grabbing |
| AB03 | Split Screen | Before/after contrasts |
| CN02 | Movie Poster | Epic, dramatic hooks |
| IL05 | Vintage Poster | Propaganda aesthetic (on brand) |

---

## Quality Reference

### What Works (from research)
- **Specific camera language** improves realism: "85mm lens, f/2.0 aperture, eye-level angle"
- **Composition specified first** produces better layouts (diffusion locks layout early)
- **Three-point lighting descriptions** give professional-grade results
- **Shallow DOF** (f/1.8-f/2.8) separates subject from background cleanly
- **Structured JSON** beats natural language for consistency and reproducibility

### What Doesn't Work
- **Keyword salad** ("8K, 4K, hyper-realistic, ultra-detailed") — can actually degrade quality
- **Meta tokens** ("ARRI ALEXA 35", "IMG_1234.ARW") — inconsistent results, model-dependent
- **Vague lighting** ("good lighting") — always specify direction, type, temperature
- **Generic composition** ("centered, rule of thirds") — be specific about placement

### Effective Quality Signals
Instead of keyword salad, use specific professional terms:
- Camera: specific lens (35mm, 85mm, 135mm), aperture (f/1.8, f/2.8), shot type
- Lighting: specific setup (Rembrandt, loop, butterfly, split), direction, quality (soft/hard)
- Material: specific textures (subsurface scattering, matte skin, brushed metal)
- Composition: specific placement (right third, bottom two-thirds, eyes at horizon line)

---

## File References

| File | Contents |
|------|----------|
| `references/BRAND_VISUAL_SYSTEM.md` | Full brand system: colors, typography, photos, character defaults, environment rules, reverse-engineering workflow |
| `references/TEMPLATES.md` | 8 pre-built JSON templates for every content type |
| `references/AI_AVATAR_CLONE_TECHNIQUE.md` | Identity-preserving prompts, face-lock technique, setting library for AI avatar content (from @nicola.ai) |
| `references/AI_AVATAR_CLONE_WORKFLOW.md` | **Reusable 5-step workflow** for building an AI avatar clone for ANY person — scrape IG, classify, curate, build profile, test & correct |
| `references/NICOLA_AI_FULL_SYSTEM.md` | **@nicola.ai complete system** — 6-step workflow (face creation, dataset, upscale, voice clone, motion gen, assembly), content strategy, tool stack (NanoBanana Pro, Flux 2.0, VEO 3.1, Kling AI, HeyGen, ElevenLabs), engagement tactics, proven results. Monitored weekly via cron. |
| `references/john_avatar_library/JOHN_AVATAR_PROFILE.md` | **the founder's AI Avatar Clone Profile** — complete identity lock, wardrobe, settings, expressions, lighting, and prompt templates |
| `references/john_avatar_library/core_references/` | 18 hand-curated reference images covering all key variations (studio, outdoor, lifestyle, angles, outfits) |
| `references/john_avatar_library/` | Full 746-image reference library (277 direct + 469 video thumbs) from Instagram Apr 2025–Apr 2026 |
| `scripts/json_to_prompt.py` | JSON-to-prompt flattening script |


## Delivery Message Rule (Hardcoded April 9, 2026)

When sharing any deliverable with the founder via Slack, the Slack message MUST include a gray context block at the bottom. COMPOSITION ORDER: Build the context block FIRST (✅ prefix per action), then compose the main body, then arrange as [body, context]. This is Rule 0 + Rule 1 in company/SKILL.md. This reminder exists here because complex builds cause rule drift by send time.
