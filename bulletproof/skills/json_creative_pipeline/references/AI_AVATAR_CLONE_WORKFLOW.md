# AI Avatar Clone Workflow — Reusable Process

> General-purpose workflow for building an AI avatar clone for ANY person by scraping their Instagram/social media. Originally built for the founder (April 2026).

---

## When to Use

- A user wants their AI likeness generated accurately across multiple images
- Building a character profile for consistent image generation
- Client onboarding where AI-generated content of them is needed
- Anyone says "build my AI clone" or "create my avatar"

---

## 5-Step Process

### Step 1: Scrape Instagram Media

Use `composio_instagram_get_ig_user_media` to pull all recent media.

```python
from sdk.integrations.composio import composio_instagram_get_ig_user_media

result = await composio_instagram_get_ig_user_media(
    user_id="<IG_USER_ID>",  # Their Instagram user ID
    limit=100,                # Max per request
    fields="id,media_type,media_url,thumbnail_url,timestamp,caption,children{media_url,media_type}"
)
```

**To find their IG user ID**: Use `composio_instagram_get_ig_user` or look up via the Instagram API.

**Download all images:**
- Direct images (`IMAGE` type): download `media_url`
- Carousel items (`CAROUSEL_ALBUM`): iterate `children` and download each `media_url`
- Videos (`VIDEO`): download `thumbnail_url` as a frame reference
- Use `httpx` with async for speed — batch 20 concurrent downloads

**Target**: 200-800 images covering 6-12 months for good variety.

### Step 2: Organize & Classify

Save to a structured library:
```
{person}_avatar_library/
├── AVATAR_PROFILE.md          # Master reference (Step 4)
├── manifest.json              # Metadata for all images
├── core_references/           # 15-25 hand-curated best images
├── img_YYYYMMDD_*.jpg         # Direct photos
└── vid_thumb_YYYYMMDD_*.jpg   # Video thumbnail frames
```

**Classification approach:**
- Visually sample images across the date range
- Look for: face clearly visible, different outfits, settings, angles, expressions, lighting
- Note: ~50% of IG images may be graphics/screenshots/other people — that's normal
- Video thumbnails are goldmines — ~85% tend to show the person speaking (studio content)

### Step 3: Curate Core References (15-25 images)

Hand-pick the best images covering these dimensions:

| Dimension | Target Coverage |
|-----------|----------------|
| **Settings** | Studio/office, outdoor, car, meeting room, lifestyle (3+ settings) |
| **Outfits** | Primary outfit (signature look), 2-3 variations, 1-2 lifestyle |
| **Angles** | Front-facing, 3/4 profile, side profile, selfie |
| **Expressions** | Speaking/teaching, confident/neutral, smiling/laughing |
| **Lighting** | Studio warm, natural daylight, overhead, golden hour |
| **Framing** | Close-up face, chest-up, half-body, full-body |

Save to `core_references/` subfolder with descriptive filenames:
`{setting}_{outfit}_{detail}_{month}{year}.jpg`

### Step 4: Build the Avatar Profile Document

Create `AVATAR_PROFILE.md` with these sections:

1. **Physical Identity Lock** — The core prompt block used in every generation:
   - Hair (type, color, length, texture — be VERY specific)
   - Skin tone
   - Eye color
   - Facial hair (style, color, density)
   - Build (height, weight, frame description)
   - Distinguishing features (scars, tattoos, unique features)
   
2. **Signature Accessories** — Items almost always present:
   - Glasses/eyewear (exact style)
   - Watch (exact model if possible)
   - Jewelry (chains, rings, bracelets)
   - Other (hats, clips, etc.)

3. **Wardrobe Library** — Tiered by frequency:
   - Tier 1 (80%): Signature daily look
   - Tier 2 (15%): Variations
   - Tier 3 (5%): Lifestyle/special

4. **Setting Library** — Common environments with lighting descriptions

5. **Expression & Pose Library** — Common poses and expressions

6. **Prompt Templates** — Ready-to-use prompt structures

7. **Reference Selection Guide** — Which core images to use for which output type

### Step 5: Ask the Person for Corrections

**CRITICAL** — Always generate a test image and ask for feedback. Common corrections:
- Hair detail (texture, density, hairline)
- Specific accessories (watch model, jewelry details)
- Build accuracy (too slim, too muscular)
- Height/proportions (especially when generating with other people)
- Skin detail (freckles, tan, texture)

Update the profile with every correction. Each correction makes ALL future generations better.

---

## Key Lessons Learned

1. **Never say "bald"** if someone has MSP or very short hair — AI models make it shiny/smooth
2. **Always specify watch models** — "luxury watch" gives random results; "AP Royal Oak Offshore Panda with leather strap" gives accuracy
3. **Build needs strong emphasis** — "athletic build" under-represents. Use "muscular build, broad shoulders, thick arms visible through fitted t-shirt"
4. **Height matters for multi-person scenes** — Always specify both heights for correct proportion
5. **Use 1-3 reference images max** per generation — too many confuses the model
6. **Pick references matching the desired output** — studio ref for studio shot, outdoor ref for outdoor shot
7. **The identity lock text block matters even with reference images** — always include both
8. **Video thumbnails are the best source** — they're usually well-lit, face-forward, and show the person consistently

---

## Identity-Preserving Prompt Technique (from @nicola.ai)

Key realism signals that prevent the "AI look":
- **Skin texture**: "photorealistic skin with visible pores" prevents plastic/CGI
- **Hair specificity**: exact texture/length/color, not vague descriptors
- **Expression precision**: "calm confidence with slight knowing smile" > "smiling"
- **Real-world lighting references**: name known setups ("Joe Rogan podcast lighting")
- **Tight framing**: chest-up preserves face detail; wide shots risk distortion
- **Camera reference**: "Shot on Sony A7IV, 85mm f/1.4" anchors photorealism
- **Anti-artifact callout**: "No AI artifacts on hands, glasses, or watch" in every prompt
