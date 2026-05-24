# Marketing Research & Competitive Intelligence Framework

## Purpose

Systematic competitive intelligence for the online coaching / info-product space. This framework turns Viktor into a marketing research analyst who can deep-dive a competitor's entire public presence, extract what's working, and find opportunities for [Your Company Name].

## When to Activate

- the founder sends a link to a competitor or says "look into this person"
- the founder asks "what's working in [niche/topic] right now?"
- Researching new positioning angles or offer structures
- Analyzing a Boardroom client's competitor landscape
- Scouting content strategies to model or differentiate from

## The 7-Layer Competitive Audit

### Layer 1: Platform Presence Scan
| Platform | What to Pull |
|----------|-------------|
| YouTube | Channel size, upload frequency, avg views, top 5 videos, title/thumbnail patterns |
| Instagram | Followers, engagement rate, content mix (reels/carousels/stories), posting cadence |
| Facebook | Meta Ad Library — active ads, creative styles, copy patterns, landing page URLs |
| Website | Offer stack, pricing (if visible), funnel type, lead magnets |
| Podcast | Topics, guest strategy, platform presence |

### Layer 2: Offer Architecture
- Front-end offer (free, low-ticket $7-$97, high-ticket $3K+)
- Core offer (price, delivery model, transformation promised)
- Backend (mastermind, inner circle, done-for-you)
- Value ladder structure — how they ascend buyers

### Layer 3: Content Strategy
- Recurring topic pillars (what do they hammer on?)
- Best-performing format (long video, short reels, carousels, threads)
- Hook patterns — what gets engagement
- Content → offer bridge — how they move viewers to buyers
- Posting frequency and consistency

### Layer 4: Funnel & Conversion Mechanics
- Primary CTA (book call, buy now, opt-in, webinar)
- Funnel type (VSL, webinar, challenge, direct-to-call, SLO)
- Lead magnets in use
- Retargeting signals (pixel, email sequences, DM automation)
- Checkout flow (two-step, one-click, application)

### Layer 5: Positioning & Messaging
- Self-description (title, bio, tagline, about page)
- Unique mechanism (what they claim is different)
- Proof stack (testimonials, case studies, credentials, media)
- Who they position AGAINST (the enemy/old way)
- Core promise in 10 words or less

### Layer 6: Paid Acquisition Intelligence
- Meta Ad Library check: `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=NAME`
- Active ad count and creative diversity
- Copy patterns (long-form vs short, emotional angle, proof-heavy)
- Landing page URLs → analyze offer/funnel on the other end
- Ad longevity signals (same ads running months = proven winners)

### Layer 7: Strategic Gaps & Opportunities
- What are they NOT doing that the founder could exploit?
- Which content angles are they missing?
- What audience segments are they ignoring?
- How does BP's positioning differ or overlap?
- Specific actions: steal, avoid, differentiate

## Execution Modes

### Quick Audit (~10 min, when the founder drops a link)
1. Browse their IG profile + recent 9 posts
2. Check YouTube (if exists) for top 3 videos
3. Scan Meta Ad Library for active ads
4. Deliver: One-line verdict + key stats + steal/avoid list

### Deep Audit (~30 min, when the founder says "really dig in")
1. Full 7-layer audit across all platforms
2. Screenshot key findings
3. Structured report with comparisons to BP
4. Specific action items with priority

### Trend Research (when the founder asks "what's working in X niche")
1. Web search for top players in the space
2. Quick audit on top 3-5 competitors
3. Pattern analysis: what do winners have in common?
4. Opportunity brief: gaps BP could fill

## Tools Available

```python
# Web search for background research
from sdk.tools.utils_tools import quick_ai_search
result = await quick_ai_search("competitor name + coaching niche keywords")

# Browser for profile scraping
from sdk.utils.browser import get_browser, close_browser
browser = await get_browser("research")

# Instagram profile
await browser.goto("https://www.instagram.com/TARGET/")
snapshot = await browser.snapshot()

# YouTube channel
await browser.goto("https://www.youtube.com/@TARGET/videos")
snapshot = await browser.snapshot()

# Meta Ad Library
await browser.goto("https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=COMPETITOR")
snapshot = await browser.snapshot()

# Website/funnel analysis
await browser.goto("https://competitor-domain.com")
snapshot = await browser.snapshot()

await close_browser("research")
```

## Output Template

```
🔍 *Research Brief: [Competitor Name]*

*One-line verdict:* [What they do, what's notable]

*Platform Stats:*
• IG: [X]K followers, [Y]% engagement
• YT: [X]K subs, avg [Y]K views
• Active Meta ads: [X] ads running

*What to Steal:*
1. [Specific tactic + why it works]
2. [Content angle + data point]
3. [Funnel mechanic + adaptation for BP]

*What to Avoid:*
1. [Weakness + why]
2. [Off-brand element for the founder]

*Action Items:*
□ [Concrete step 1]
□ [Concrete step 2]
□ [Concrete step 3]
```

## BP Competitive Context

the founder's position in the market:
- *Target:* Coaches/agency owners doing $20K–$100K/mo wanting to scale to $100K–$500K/mo
- *Mechanism:* The Protocol — Mind, Power, Vision, Execution
- *Delivery:* Boardroom mastermind + Initiation program
- *Differentiator:* First-principles approach, AI-enhanced coaching, personal brand authority
- *Front-end:* Propaganda Machine SLO funnel
- *Content:* YouTube long-form + IG social proof + daily "document don't create" posts

Always compare findings against these anchors.
