# Pre-Built JSON Templates — [Your Company Name]

Pick the template matching your content type. Fill in the variable fields. Override defaults as needed.

---

## Template 1: `ig_carousel_type_l` — Teaching Carousel Slide

Type L profile header format. the founder's preferred carousel style (April 2026).

```json
{
  "$schema": "bulletproof_creative_v2",
  "meta": {
    "template": "ig_carousel_type_l",
    "format": "ig_carousel_slide",
    "aspect_ratio": "4:5"
  },
  "canvas": {
    "width": 2160,
    "height": 2700,
    "background": {
      "type": "solid",
      "color": "#0A0A0A"
    },
    "overlay": {
      "dot_grid": true,
      "dot_color": "rgba(255,255,255,0.14)",
      "dot_spacing": 60
    }
  },
  "style": {
    "rendering": "Clean graphic design, dark minimal aesthetic",
    "color_palette": {
      "background": "#0A0A0A",
      "text_primary": "#FFFFFF",
      "text_secondary": "rgba(255,255,255,0.45)"
    },
    "mood": "authoritative, personal, clean"
  },
  "subjects": [
    {
      "id": "profile_header",
      "type": "profile_element",
      "photo": "/work/ad_creative_pack/v4/john_solo_test.jpg",
      "photo_size": "80px diameter circle",
      "name": "the founder",
      "handle": "@bulletproof.the founder",
      "position": { "vertical": "top 5%", "horizontal": "center" }
    }
  ],
  "text_overlays": [
    {
      "id": "key_statement",
      "content": "[BOLD KEY POINT HERE]",
      "position": { "vertical": "center", "horizontal": "left 5%" },
      "typography": {
        "font": "[your brand font]",
        "weight": 700,
        "size": "80-90px at 2x",
        "color": "#FFFFFF",
        "alignment": "left"
      }
    },
    {
      "id": "supporting_text",
      "content": "[Supporting context here]",
      "position": { "vertical": "below key_statement", "horizontal": "left 5%" },
      "typography": {
        "font": "[your brand font]",
        "weight": 400,
        "size": "80-90px at 2x",
        "color": "#FFFFFF",
        "alignment": "left"
      }
    }
  ],
  "brand_elements": {
    "chevron": { "show": true, "position": "bottom-right", "opacity": 0.25 }
  },
  "composition": {
    "layout": "Profile header top, left-aligned text centered vertically, generous spacing",
    "negative_space": "high",
    "rule": "One idea per slide. 2-3 text blocks max."
  },
  "constraints": {
    "no_badge": true,
    "no_colored_accents": true,
    "notes": "Pure white on near-black. Personal brand feel."
  }
}
```

---

## Template 2: `ig_static_post` — Single Image IG Post

For standalone IG feed posts.

```json
{
  "$schema": "bulletproof_creative_v2",
  "meta": {
    "template": "ig_static_post",
    "format": "static_image",
    "aspect_ratio": "4:5"
  },
  "canvas": {
    "width": 1080,
    "height": 1350,
    "background": {
      "type": "scene",
      "description": "[Describe scene or use solid color]"
    }
  },
  "style": {
    "rendering": "[Style: e.g., Warm 3D Pixar-quality, hyper-realistic photo, etc.]",
    "color_palette": {
      "primary_bg": "#000000",
      "accent": "[your brand color]",
      "text_primary": "#FFFFFF",
      "text_accent": "[your brand color]"
    },
    "mood": "aspirational, clean, arrived"
  },
  "scene": {
    "setting": "[e.g., Modern minimalist home office]",
    "environment_details": ["[Detail 1]", "[Detail 2]"],
    "time_of_day": "morning golden hour",
    "atmosphere": "peaceful, successful, freedom"
  },
  "camera": {
    "angle": "slightly below eye level, looking up (power position)",
    "shot_type": "medium close-up",
    "lens": "85mm equivalent",
    "depth_of_field": "f/2.8, subject sharp, background blurred"
  },
  "lighting": {
    "type": "three-point studio",
    "key_light": "warm soft from upper right, 45 degrees",
    "fill_light": "cool blue ambient from left",
    "rim_light": "subtle backlight edge highlight",
    "overall_mood": "warm, inviting, premium"
  },
  "subjects": [
    {
      "id": "subject_01",
      "type": "person",
      "description": "Male coach, early 30s, athletic build, well-groomed",
      "pose": "[Describe pose]",
      "expression": "Calm confidence, slight knowing smile, direct eye contact",
      "clothing": "Fitted black crew neck t-shirt, clean modern watch"
    }
  ],
  "text_overlays": [
    {
      "id": "headline",
      "content": "[HEADLINE TEXT]",
      "position": { "vertical": "top 15%", "horizontal": "center" },
      "typography": {
        "font": "[your brand font]",
        "weight": 700,
        "size": "48px",
        "color": "#FFFFFF",
        "transform": "uppercase",
        "letter_spacing": "-0.02em"
      },
      "effects": { "drop_shadow": "0 2px 8px rgba(0,0,0,0.5)" }
    }
  ],
  "constraints": {
    "avoid_elements": ["corporate environments", "ties", "suits", "gold accents"]
  }
}
```

---

## Template 3: `ig_quote_card` — Quote Card

Text-only quote graphic. No photo needed.

```json
{
  "$schema": "bulletproof_creative_v2",
  "meta": {
    "template": "ig_quote_card",
    "format": "static_image",
    "aspect_ratio": "4:5"
  },
  "canvas": {
    "width": 1080,
    "height": 1350,
    "background": {
      "type": "solid",
      "color": "#0A0A0A"
    },
    "overlay": {
      "dot_grid": true,
      "dot_color": "rgba(255,255,255,0.14)",
      "dot_spacing": 30
    }
  },
  "style": {
    "rendering": "Clean minimalist graphic design",
    "color_palette": {
      "background": "#0A0A0A",
      "text_primary": "#FFFFFF",
      "accent": "[your brand color]"
    },
    "mood": "bold, direct, authoritative"
  },
  "text_overlays": [
    {
      "id": "quote",
      "content": "[QUOTE TEXT HERE]",
      "position": { "vertical": "center", "horizontal": "center" },
      "typography": {
        "font": "[your brand font]",
        "weight": 700,
        "size": "52px",
        "color": "#FFFFFF",
        "alignment": "center",
        "line_height": 1.35
      }
    },
    {
      "id": "attribution",
      "content": "- the founder",
      "position": { "vertical": "below quote, 15px gap", "horizontal": "center" },
      "typography": {
        "font": "[your brand font]",
        "weight": 400,
        "size": "28px",
        "color": "rgba(255,255,255,0.45)",
        "alignment": "center"
      }
    }
  ],
  "brand_elements": {
    "logo": { "show": false }
  },
  "composition": {
    "layout": "Quote centered vertically with generous padding on all sides",
    "negative_space": "very high",
    "focal_point": "The words themselves"
  },
  "constraints": {
    "no_photos": true,
    "no_illustrations": true,
    "notes": "Pure text. Let the words do the work."
  }
}
```

---

## Template 4: `explainer_graphic` — Concept Visualization

For diagrams, frameworks, concept explanations.

```json
{
  "$schema": "bulletproof_creative_v2",
  "meta": {
    "template": "explainer_graphic",
    "format": "static_image",
    "aspect_ratio": "4:5"
  },
  "canvas": {
    "width": 1080,
    "height": 1350,
    "background": {
      "type": "solid",
      "color": "#0A0A0A"
    },
    "overlay": {
      "dot_grid": true,
      "dot_color": "rgba(255,255,255,0.14)",
      "dot_spacing": 30
    }
  },
  "style": {
    "rendering": "Clean infographic design, minimal, modern",
    "color_palette": {
      "background": "#0A0A0A",
      "text_primary": "#FFFFFF",
      "accent": "[your brand color]",
      "semantic_green": "#00C062",
      "semantic_yellow": "#FCD300",
      "semantic_red": "#D7310E"
    },
    "mood": "educational, clear, authoritative"
  },
  "text_overlays": [
    {
      "id": "title",
      "content": "[FRAMEWORK/CONCEPT NAME]",
      "position": { "vertical": "top 8%", "horizontal": "center" },
      "typography": {
        "font": "[your brand font]",
        "weight": 700,
        "size": "42px",
        "color": "#FFFFFF",
        "alignment": "center"
      }
    },
    {
      "id": "subtitle",
      "content": "[Supporting context]",
      "position": { "vertical": "below title", "horizontal": "center" },
      "typography": {
        "font": "[your brand font]",
        "weight": 400,
        "size": "24px",
        "color": "rgba(255,255,255,0.45)",
        "alignment": "center"
      }
    }
  ],
  "diagram": {
    "type": "[flow | comparison | hierarchy | spectrum | matrix]",
    "elements": "[Describe the visual elements: boxes, arrows, icons, etc.]",
    "layout": "[How elements are arranged]",
    "colors": "Use semantic colors for stages/categories"
  },
  "composition": {
    "layout": "Title top, diagram center, generous margins",
    "negative_space": "medium-high",
    "focal_point": "The diagram/visual explanation"
  }
}
```

---

## Template 5: `youtube_thumbnail` — YouTube Thumbnail

16:9 format, high contrast, face-focused.

```json
{
  "$schema": "bulletproof_creative_v2",
  "meta": {
    "template": "youtube_thumbnail",
    "format": "thumbnail",
    "aspect_ratio": "16:9"
  },
  "canvas": {
    "width": 1920,
    "height": 1080,
    "background": {
      "type": "scene",
      "description": "[Dark gradient or scene background]"
    }
  },
  "style": {
    "rendering": "[Style: realistic photo, 3D Pixar, etc.]",
    "color_palette": {
      "primary_bg": "#000000",
      "accent": "[your brand color]",
      "text_primary": "#FFFFFF",
      "text_accent": "[your brand color]"
    },
    "mood": "high energy, curiosity-inducing"
  },
  "camera": {
    "angle": "eye level or slightly below",
    "shot_type": "medium close-up",
    "lens": "35mm wide",
    "depth_of_field": "f/2.0, face sharp"
  },
  "lighting": {
    "type": "dramatic two-point",
    "key_light": "bright from camera-right, hard edge",
    "fill_light": "minimal, deep shadows on opposite side",
    "overall_mood": "high contrast, punchy"
  },
  "subjects": [
    {
      "id": "the founder",
      "type": "person",
      "description": "Male, early 30s, athletic, well-groomed",
      "position": { "x": "right third", "y": "center" },
      "pose": "[Expressive pose matching video topic]",
      "expression": "[Matching emotion: surprise, intensity, confidence]",
      "clothing": "Fitted black crew neck t-shirt"
    }
  ],
  "text_overlays": [
    {
      "id": "title",
      "content": "[2-5 WORD HOOK]",
      "position": { "vertical": "center", "horizontal": "left third" },
      "typography": {
        "font": "[your brand font]",
        "weight": 700,
        "size": "96px",
        "color": "#FFFFFF",
        "transform": "uppercase"
      },
      "effects": { "drop_shadow": "0 4px 12px rgba(0,0,0,0.8)" }
    }
  ],
  "composition": {
    "layout": "Face on right, text on left, no clutter",
    "focal_point": "the founder's face + headline text",
    "negative_space": "medium, clean background",
    "rule": "Must read clearly at 120x68px mobile thumbnail size"
  },
  "constraints": {
    "avoid_elements": ["small text", "busy backgrounds", "low contrast"],
    "notes": "Thumbnails must be legible at tiny mobile sizes. Big face, big text, high contrast."
  }
}
```

---

## Template 6: `twitter_image` — X/Twitter Image Post

16:9 landscape format for X/Twitter.

```json
{
  "$schema": "bulletproof_creative_v2",
  "meta": {
    "template": "twitter_image",
    "format": "static_image",
    "aspect_ratio": "16:9"
  },
  "canvas": {
    "width": 1600,
    "height": 900,
    "background": {
      "type": "solid",
      "color": "#0A0A0A"
    }
  },
  "style": {
    "rendering": "Clean graphic design, dark theme",
    "color_palette": {
      "background": "#0A0A0A",
      "text_primary": "#FFFFFF",
      "accent": "[your brand color]"
    },
    "mood": "professional, direct, clean"
  },
  "text_overlays": [
    {
      "id": "headline",
      "content": "[MAIN MESSAGE]",
      "position": { "vertical": "center", "horizontal": "center" },
      "typography": {
        "font": "[your brand font]",
        "weight": 700,
        "size": "64px",
        "color": "#FFFFFF",
        "alignment": "center"
      }
    }
  ],
  "brand_elements": {
    "handle": { "show": true, "text": "@bulletproof.the founder", "position": "bottom-right", "opacity": 0.4 }
  },
  "composition": {
    "layout": "Centered text, wide format, clean edges",
    "negative_space": "high"
  }
}
```

---

## Template 7: `pm_ad_creative` — Propaganda Machine Ad

The core PM ad template. 4:5 for IG Feed + Stories.

```json
{
  "$schema": "bulletproof_creative_v2",
  "meta": {
    "template": "pm_ad_creative",
    "format": "static_ad",
    "aspect_ratio": "4:5",
    "naming_convention": "[TYPE]-[###] | [FORMAT] | [STYLE] | [ANGLE] | [AVATAR] | [AR]"
  },
  "canvas": {
    "width": 1080,
    "height": 1350,
    "background": {
      "type": "scene",
      "description": "[Scene-rendered or solid black]"
    }
  },
  "style": {
    "style_id": "[3D01|PR01|IL01|etc]",
    "style_name": "[Pixar|Lifestyle Photo|Comic Book|etc]",
    "rendering": "[Full rendering description]",
    "color_palette": {
      "primary_bg": "#000000",
      "accent": "[your brand color]",
      "text_primary": "#FFFFFF",
      "text_accent": "[your brand color]",
      "pain_color": "#EF4444",
      "success_color": "#22C55E"
    },
    "mood": "[aspirational|urgent|empathetic|etc]"
  },
  "scene": {
    "setting": "[Home office, not corporate]",
    "environment_details": ["[Detail 1]", "[Detail 2]"],
    "time_of_day": "[morning golden hour|night|etc]",
    "atmosphere": "[peaceful|tense|energetic|etc]"
  },
  "camera": {
    "angle": "slightly below eye level, looking up (power position)",
    "shot_type": "[close-up|medium|wide]",
    "lens": "[35mm|50mm|85mm]",
    "depth_of_field": "f/2.8, subject sharp",
    "distance": "[close|medium|establishing]"
  },
  "lighting": {
    "type": "three-point studio",
    "key_light": "warm soft from upper right, 45 degrees",
    "fill_light": "cool blue ambient from left",
    "rim_light": "subtle backlight edge highlight",
    "contrast": "medium-high",
    "temperature": "warm",
    "overall_mood": "warm, inviting, premium"
  },
  "subjects": [
    {
      "id": "subject_01",
      "type": "person",
      "description": "Male coach, early 30s, athletic build, well-groomed",
      "position": { "x": "center", "y": "center-bottom third", "scale": "0.6 of frame height" },
      "pose": "[Describe pose]",
      "expression": "[See expression variants in brand system]",
      "clothing": "Fitted black crew neck t-shirt, clean modern watch"
    }
  ],
  "props": [
    {
      "id": "prop_01",
      "type": "[laptop|phone|etc]",
      "description": "[Prop description with specifics]",
      "position": "[Position in frame]"
    }
  ],
  "text_overlays": [
    {
      "id": "headline",
      "content": "[HEADLINE]",
      "position": { "vertical": "top 15%", "horizontal": "center" },
      "typography": {
        "font": "[your brand font]",
        "weight": 700,
        "size": "48px",
        "color": "#FFFFFF",
        "transform": "uppercase",
        "letter_spacing": "-0.02em"
      },
      "effects": { "drop_shadow": "0 2px 8px rgba(0,0,0,0.5)" }
    },
    {
      "id": "subheadline",
      "content": "[Subheadline]",
      "position": { "vertical": "below headline", "horizontal": "center" },
      "typography": {
        "font": "[your brand font]",
        "weight": 700,
        "size": "36px",
        "color": "[your brand color]"
      }
    }
  ],
  "brand_elements": {
    "logo": { "show": false },
    "badge": { "show": false }
  },
  "composition": {
    "focal_point": "[What draws the eye first]",
    "layout": "[How elements are arranged]",
    "rule_of_thirds": "[Subject and text placement on grid]",
    "negative_space": "Top 25% reserved for text overlays",
    "visual_flow": "[Eye path through the image]"
  },
  "constraints": {
    "avoid_elements": [
      "corporate environments", "ties", "suits", "gold accents",
      "sales call imagery", "extra limbs", "distorted faces"
    ]
  }
}
```

---

## Template 8: `screenshot_post` — IG Screenshot Tease

Uses the existing screenshot post system. This template is for reference only. Use `skills/ig_screenshot_post/` for actual generation.

```json
{
  "$schema": "bulletproof_creative_v2",
  "meta": {
    "template": "screenshot_post",
    "format": "ig_story_post",
    "aspect_ratio": "9:16",
    "notes": "Use ig_screenshot_post skill for actual generation"
  },
  "canvas": {
    "width": 1080,
    "height": 1920,
    "background": { "type": "solid", "color": "#000000" },
    "overlay": { "dots_background": "[skill-reference] }
  },
  "style": {
    "color_palette": {
      "background": "#000000",
      "text": "#FFFFFF",
      "highlight": "rgb(255,225,30)"
    }
  },
  "layout_stack": [
    { "element": "logo", "source": "[skill-reference] "blend": "screen" },
    { "element": "headline", "font": "[your brand font] ExtraBold", "size": "66px at 1x", "lines": ["[Line 1]", "[Line 2]"] },
    { "element": "screenshot", "width": "64.5% canvas", "corners": "15px rounded", "shadow": true },
    { "element": "read_caption", "text": "Read caption 👇", "size": "38px at 1x" }
  ],
  "highlights": {
    "color": "rgb(255,225,30)",
    "blend_mode": "multiply",
    "regions": "Coordinate bounding boxes on original screenshot"
  }
}
```

---

## Using Templates

1. **Pick template** based on content type
2. **Fill `[BRACKETED]` fields** with your specific content
3. **Override defaults** if the brief requires something different
4. **Feed to pipeline** ... Step 3 (JSON Blueprint) of the 5-step pipeline
5. **Flatten to prompt** using the v2 prompt order (see pipeline SKILL.md)
