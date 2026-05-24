---
name: ig_carousel_style
description: "Use when creating any Instagram carousel slide, graphic, or IG visual content for @bulletproof.the founder. DO NOT trigger for non-Instagram graphics, ad creatives (use json_creative_pipeline), or YouTube thumbnails."
---

# Instagram Carousel Design System — @bulletproof.the founder

## ⛔ MANDATORY RULE — NO CODE RENDERING (April 2026)

**NEVER render carousel slides, graphics, or any visual content from Python/Pillow/code.**
**ALWAYS use the image generator (`coworker_text2im`) for ALL image creation.**

This is absolute. No exceptions. No "just this once." No rendering scripts.
The style guide below is for UNDERSTANDING the design system so you can write accurate image generation prompts — NOT for building code renderers.

---

## Quick Reference
- **Canvas**: 2160×2700px (4:5 ratio, exports at 1080×1350)
- **Font**: [your brand font] (variable weight, 100-900)
- **Background**: #0A0A0A (near-black, NOT pure black)
- **Dot Grid**: rgba(255,255,255,0.14), 60px spacing at 2x
- **Badge**: "BULLETPROOF BOARDROOM" — metallic gray embossed look (PNG asset)
- **Chevron**: ›› bottom-right, semi-transparent
- **Padding**: 5% all sides (108px at 2160w)

## Fonts
- Variable upright: `/work/fonts/inter_tight/InterTight-Variable.ttf`
- Variable italic: `/work/fonts/inter_tight/InterTight-Variable-Italic.ttf`
- Set weight via `font.set_variation_by_axes([weight])` where weight is 100-900

## New Carousel Template (April 2026)
- **Type L: Profile Header Text Slide** — the founder's new preferred teaching carousel style
- Profile pic + "the founder" + "@bulletproof.the founder" header on EVERY slide
- LEFT-aligned text on content slides, CENTER-aligned on closing slide
- Bold (700) for key statements, regular (400) for supporting text — hierarchy within each slide
- No badge, no colors — pure white on near-black, personal brand feel
- Pattern: A(photo cover) → L L L... → L(closing centered)
- Canva source: "Good Luck" carousel (April 3, 2026)
- See `references/STYLE_GUIDE.md` → TYPE L for full spec

## Reference
See `references/STYLE_GUIDE.md` for the full hyper-detailed spec — use this to write accurate image generation prompts.


## Delivery Message Rule (Hardcoded April 9, 2026)

When sharing any deliverable with the founder via Slack, the Slack message MUST include a gray context block at the bottom. COMPOSITION ORDER: Build the context block FIRST (✅ prefix per action), then compose the main body, then arrange as [body, context]. This is Rule 0 + Rule 1 in company/SKILL.md. This reminder exists here because complex builds cause rule drift by send time.
