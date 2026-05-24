# a premium ad scaling mentor — "How To FORCE Meta To Bring You Only Ideal Buyers (Pixel Conditioning)"

**Source:** https://youtu.be/LUTXzYY09BY
**Published:** 2026-03-28

## Summary

Jeremy delivers a deep technical breakdown of why businesses experience inconsistent lead quality on Meta ads and how to fix it through pixel conditioning and campaign consolidation. The core problem: when your pixel doesn't get enough conversion data reported back fast enough, Meta's algorithm swings through random audience pockets, causing weeks of bad leads sandwiched between occasional good weeks.

The two forces that control who sees your ads are messaging (everything from ad copy to landing page to VSL script) and pixel conditioning (which standard event you optimize for, how much data flows back, and campaign structure). Jeremy walks through a detailed case study of an Inner Circle member who refuses to consolidate campaigns or change his optimization event despite getting only 4-10 conversions per day spread across 5 campaigns and 10 ad sets.

He also introduces the concept of Total Addressable Market (TAM) as a new algorithmic variable. Businesses with smaller TAMs can maintain stable audiences with fewer conversions, while larger-TAM businesses need significantly more data. The video closes with Meta's "full funnel event reporting" best practice, which means firing standard events and custom conversions at every stage of the funnel (not just the final conversion) to send more positive signals back to the algorithm.

## Key Concepts

### 1. The Two Audience Controls
- **Messaging** controls the audience FIRST. This includes: ad copy, video scripts, images, headlines, landing page copy, VSL content, and all funnel pages the pixel touches
- **Pixel Conditioning** controls the audience SECOND. This includes: which standard event you optimize for, historical conversion data, and campaign structure
- Meta has ~52,000 data points per user, updated in real time
- When you first launch, you have the highest probability of reaching the right audience (before data starts influencing)

### 2. The "Random Audience Swing" Problem
- If not enough conversions report back to the results column within a short duration, Meta's algorithm changes audience pockets
- Pattern: 1 good week, 2 bad weeks, 1 good week, 4 bad weeks, etc.
- Historical benchmark: 50 conversions per week per ad set to exit learning mode
- This number now varies based on TAM and standard event selected
- **TAM is now factored into the algorithm**: small TAM businesses can maintain audience stability with ~12 conversions/week; large TAM businesses may need 50+ and still experience swings

### 3. Campaign Consolidation Best Practices
- Spreading data across multiple campaigns/ad sets dilutes signals
- Case study: client had 5 campaigns, 10 ad sets, only 4-10 conversions/day total
- Solution: consolidate to 1 campaign, 1-2 ad sets to concentrate data into fewer results columns
- Even with consolidation, still best to optimize for a higher-funnel event if bottom-funnel data is too thin

### 4. Optimize for Higher-Funnel Events When Data Is Thin
- If your highest-intent event (e.g., qualified booked calls) doesn't generate enough daily volume, move up the funnel
- Example events in order (highest to lowest volume): opt-in > webinar showed > stayed until pitch > viewed application > qualified applicant > viewed scheduler > booked qualified call > showed to call > purchased
- Pick the highest-intent event that still gives enough weekly volume to maintain audience stability
- Don't stubbornly optimize for the final event if you can't feed the algorithm enough data

### 5. Full Funnel Event Reporting
- Meta's recommended best practice (recent months)
- Fire standard events AND custom conversions at EVERY stage of the funnel, not just what you optimize for
- Example: view_content on opt-in page, lead on webinar signup, custom conversions for stayed-till-pitch, viewed app, etc.
- This sends more positive signals to the algorithm even though you're only optimizing for one event
- Helps maintain audience stability and keeps CPMs dialed in
- Addresses reported issues with landing page view tracking degradation

### 6. Pro Tip: Withhold Data to Force Audience Switches
- When stuck in the WRONG audience pocket, intentionally withhold data from reporting back to the results column
- This forces the algorithm to seek new audiences
- Alternative: relaunch the campaign entirely to reset the machine learning model
- When in the RIGHT pocket: "gas it" (increase spend to maximize conversions while audience is good)

## Boardroom Relevance

**Directly applicable to the founder's SLO funnel and retargeting system:**
- the founder's 87 ad sets at $5/day retargeting setup means each ad set gets minimal conversion data individually. The TAM insight matters here since his warm audience (~550 contacts) is small, which per Jeremy means he can maintain audience stability with fewer conversions per ad set
- The full funnel event reporting best practice should be audited against the founder's Propaganda Machine funnel. Are standard events firing at every stage (PM purchase, BSL bump, SCCS upsell, assessment form, Boardroom application)?
- The "gas it when you're in the right pocket" principle aligns with the founder's approach of monitoring daily cash/lead flow
- Campaign consolidation advice is relevant for any Boardroom members running fragmented campaign structures

**For Boardroom client coaching:**
- This is the #1 video to reference when a member complains about inconsistent lead quality
- The TAM variable explanation is particularly useful for niche coaching businesses (small TAM = need less data)
- Full funnel event reporting is an actionable takeaway any member can implement immediately

## Cross-Reference

- **Directly reinforces and expands** `pixel-conditioning.md` (the skills file) and the Pixel Conditioning section in `competitive-advantages.md` - this video adds the TAM variable, full funnel event reporting, and the "withhold data to force audience switch" tactic
- **Connects to** `content-ads-cold-traffic.md` - messaging as the first audience control aligns with content ad strategy
- **Connects to** `call-funnel-blueprint.md` - the case study walkthrough (webinar > app > qualified call) directly maps to call funnel optimization
- **Connects to** `scaling-ads-15k-day.md` - campaign consolidation best practices are essential at scale
- **Connects to** `stabilize-cac-scaling.md` - the random audience swing problem is a root cause of CAC instability
- **Connects to** `creative-family-micro-tests.md` - testing framework needs to account for data volume per ad set

## Key Quotes

1. "There's two things that control who you get in front of... messaging and then pixel conditioning. These are the big two."

2. "If you do not get enough of the right people to hit this results column within a short duration of time, you are going to experience that random audience swing very often."

3. "TAM is officially factored into this equation from what it seems... the one that requires more data has a much larger total addressable market."

4. "When you're in the right pocket, gas it. When you're in the wrong pocket... withhold the data that reports back to the results column when you intentionally are trying to get it to switch audiences."

5. "Full funnel event reporting... any single place that pixel touches, reporting back all of that data... this has been a best practice they've articulated for a few months now."
