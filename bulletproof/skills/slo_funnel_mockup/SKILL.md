---
name: slo_funnel_mockup
description: "Use when the founder asks to mock up or design a low-ticket SLO funnel for a Boardroom client. DO NOT trigger for general funnel strategy discussions, PM funnel analysis (use propaganda_machine), or non-SLO offer architecture."
---

## Overview

Creates a complete low-ticket SLO funnel mockup for any Boardroom client. The output is a branded PDF that the founder can send to the client with the entire funnel mapped out — from cold ad click to high-ticket backend.

## When to Use

- the founder asks to "mock up a low ticket offer" for a client
- the founder wants to create an SLO/book funnel for a Boardroom member
- Client needs help designing a front-end offer that self-liquidates ad spend
- Any time the founder says "create a quick low ticket offer mockup"

## Research Process

### Step 1: Client Intelligence
1. **Circle posts** — Pull ALL posts by the client (use Circle API, search by name, get community_member_id)
2. **Coaching call notes** — Check Fireflies transcripts for recent calls with the client
3. **Onboarding form** — Check JotForm or ClickUp for their intake data
4. **Current website** — Browse their main URL with the browser skill
5. **YouTube/social** — Browse their channel for branding, content style, subscriber count

### Step 2: Branding Extraction
- Screenshot their website (homepage, VSL page)
- Note exact colors (hex), fonts, logo style, dark/light theme
- Capture their tagline, qualifying language, avatar description
- Note their notable clients / case studies for social proof

### Step 3: Offer Architecture Design
Follow the agency scaling expert's Low-Ticket to High-Ticket framework:
- **Front-end** ($17-$47): Teaches the WHAT and WHY, not the HOW
- **Order bump** ($27-$67): Speed/convenience add-on that complements front-end
- **OTO 1** ($97-$297): Implementation/workshop — "let me walk you through it"
- **Backend** (high-ticket): Done-for-you / done-with-you — where the real money is

Key principle: Each tier has a DIFFERENT claim. The low-ticket product delivers a marginal result — enough to taste the pie, not eat it.

### Step 4: Copy & Content
Reference skills:
- `skills/copywriting/SKILL.md` — the founder's voice, Zero Cognitive Load
- `skills/copywriting/references/vsl-sales-pages.md` — OTO script patterns
- `skills/copywriting/references/offer-ecosystem.md` — Offer 1-Sheet structure
- `skills/copywriting/references/low-ticket-to-high-ticket.md`
- `skills/copywriting/references/offer-architecture.md`

## PDF Structure (Template)

The PDF should include these sections (14-20 pages):

1. **Cover page** — Client name, brand, "Prepared by Bulletproof Boardroom"
2. **Context** — Where the client is right now (from Circle/coaching data)
3. **Funnel architecture** — Visual 4-step flow with pricing
4. **Revenue math** — Per-100-buyer projections, ACV, backend scenarios
5. **Front-end offer details** — Product name, format, price, avatar, promise, guarantee, what's inside
6-7. **Sales page copy** — Section by section (Hero, Problem, Bridge, Credibility, For You If, 3 Steps, Value Stack, CTA)
8. **Order bump** — Copy + strategic logic + conversion optimization notes
9. **OTO 1** — Full page copy + module breakdown + pricing
10. **Call booking page** — Structure + post-purchase email sequence
11-12. **Ad mockups** — 3 Meta ad concepts with full copy + image direction
13. **Ad strategy** — Targeting, creative testing plan, budget guidance
14. **Implementation roadmap** — Week-by-week launch plan
15. **KPIs** — Metrics targets + closing notes

## Technical Implementation

### PDF Generation
Use the `pdf_creation` skill (WeasyPrint + PyMuPDF):
- Write HTML to a file first (avoid ARG_MAX limits)
- Match client's branding colors in CSS variables
- Use Google Fonts (Plus Jakarta Sans + DM Sans work well for dark themes)
- Dark backgrounds with light text for coaching industry clients

### Template HTML
The base template is at: `skills/slo_funnel_mockup/references/template.html`
Customize CSS variables for each client's brand colors.

### Script
```bash
uv run python skills/slo_funnel_mockup/scripts/generate_pdf.py
```

## Past Examples

| Client | Date | Key Decisions |
|--------|------|---------------|
| a coaching client | April 2026 | $37 Book Funnel Blueprint → $47 AI Author Toolkit → $197 Masterclass → $25K DFY. Dark navy/blue brand. AI-powered book writing as core differentiator. |

## Key Learnings
- Write HTML to a file, then read from file in Python script (bash inline HTML fails at ~65KB ARG_MAX)
- Always note any Meta ad account issues (bans, restrictions)
- Include a "Quick Win" section — most clients already have organic traffic they're not using
- Call out that the front-end product should use content they already have (YouTube, podcast, etc.)
- Always match the client's exact brand style — screenshot their site first
