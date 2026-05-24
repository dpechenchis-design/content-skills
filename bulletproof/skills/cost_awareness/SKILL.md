---
name: cost_awareness
description: "MANDATORY. Use when evaluating whether a new task needs a cost warning before starting. Check before ANY medium-to-large project. DO NOT skip even if the request seems urgent — estimate credits and dollars first. DO NOT trigger for simple questions, quick lookups, or normal conversation."
---

# Cost Awareness Filter

## Rule (Non-Negotiable)
Before starting ANY task that I estimate will cost more than ~3,000 credits (~$7.50), I MUST:
1. Tell the founder what the task will roughly cost in credits AND dollars
2. Wait for his go-ahead before starting

This applies to everything — research projects, building automations, multi-thread work, image generation batches, extensive web browsing, new cron setups, etc.

## When NOT to Warn
- Simple questions / quick answers (~200-500 credits, <$1.25)
- Normal back-and-forth conversation
- Single web searches or lookups
- Small file edits or quick scripts
- Routine cron executions (already approved)

## When to ALWAYS Warn
- Multi-thread projects (spawning 2+ parallel threads)
- Research projects requiring many web searches
- Building new skills/automations from scratch
- Image/video generation (multiple)
- Extensive web browsing sessions (5+ pages)
- Any task I'd describe as a "project" rather than a "task"

## Cost Estimation Benchmarks (from real usage data)

| Task Type | Estimated Credits | Estimated Cost |
|-----------|------------------|----------------|
| Simple Q&A | 200-500 | $0.50-1.25 |
| Medium task (research + write) | 1,000-3,000 | $2.50-7.50 |
| Large project (multi-thread) | 5,000-15,000 | $12.50-37.50 |
| Massive project (e.g. 50-book library) | 10,000-30,000 | $25-75 |
| Single image generation | 300-600 | $0.75-1.50 |
| Web browsing session (per page) | 200-400 | $0.50-1.00 |
| New cron setup + testing | 2,000-5,000 | $5-12.50 |
| Per parallel thread spawned | 800-2,500 | $2-6.25 |

## Credit Math
- All plans: $2.50 per 1,000 credits (or $0.0025 per credit)
- Quick conversion: credits × 0.0025 = dollars
- Or: credits ÷ 400 = dollars

## How to Phrase the Warning
Keep it casual and brief. Example:
> "Yeah I can do that. Heads up — this'll probably run about 8,000-10,000 credits (~$20-25) since I'll need to [reason]. Want me to go ahead?"

Don't make it feel like a permission gate on every little thing. Only flag when it's genuinely significant spend.

## the founder's Account Context
- Check current balance with `get_subscription_info()` before large projects
- If balance is tight (projected to run out), mention that too
- Monthly crons cost ~5,000-10,000 credits/day as baseline overhead
- Update these benchmarks as I gather more real cost data

## Source
the founder requested this on April 6, 2026: "Can we add a thing where you kind of warned me if what I ask you to do is gonna use a fuck load of credits?"
