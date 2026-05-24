# Perspective Anchors — Daily Rotation

These are pulled directly from the founder's Grand Master Plan (GMP v4.0) principles, values, and operating rules. Two are shown per day in The Compass section of the daily recap. They rotate so the full set cycles every ~9 days.

## The Anchors (18 total)

### From GMP Principles
1. **Play, Don't Grind** — The best results come from lightness, not seriousness. Playfulness is the spirit at full power.
2. **When In Doubt, Zoom Out** — On a long enough timeline, today's crisis is a blip. I'm living in the good old days right now.
3. **Mental Sobriety Over Drunkenness** — I make decisions from a calm, clear, neutral state... not from fear, euphoria, or frustration.
4. **Attract, Don't Chase** — I become attractive to success by being valuable, consistent, calm, and detached from the outcome.
5. **Nothing is Ever Missing** — When something appears lost, it's just changed form. I look for where it showed up.
6. **Balance Over Polarity** — Truth lives in the center, not at the extremes. Power is neutrality: calm, clear, centered.
7. **Be Willing to Experience Anything** — Total freedom comes from knowing I can handle whatever shows up.
8. **What You Resist, Persists** — I don't fight what I don't want. I intend toward what I do want. Clean intention creates flow.
9. **The Game is 90% Mental** — The only thing separating me from the next level is mental unshakability while executing what I already know.
10. **Cause Over Effect** — I'm either the chess master or the pawn. I refuse to delegate my power to circumstances.

### From GMP Values
11. **Gratitude** — The problems I have now are the ones I once begged for, and I wouldn't trade lives with anyone.
12. **Simplicity** — I ruthlessly eliminate complexity because the leaner the machine, the more profitable and peaceful the life.
13. **Freedom** — Everything I build is in service of mental, financial, and time freedom... not just for me, but for my family and my clients.

### From GMP Operating Rules
14. **Compare today to last month, not to my destination.** Progress compounds. I trust the trajectory.
15. **Focus only on the next milestone.** 2056 doesn't need my attention today. Q2 2026 does.
16. **I act from clarity, not reaction.** If I feel urgency or panic, I pause. Decisions made from center. Always.

### From GMP Gratitude Anchors / Closing Affirmation
17. **This Moment** — There will be a day when I don't get to do this anymore. Right now, I'm living in the good old days.
18. **The Affirmation** — I have everything I need to execute today. My vision is clear. My plan is sound. My family is with me. I am not hoping this works. I am building something inevitable.

## Rotation Logic

Use a simple day-of-year based rotation:
```python
from datetime import datetime
day_of_year = datetime.now().timetuple().tm_yday
anchor_index = (day_of_year * 2) % len(anchors)
today_anchors = [anchors[anchor_index], anchors[(anchor_index + 1) % len(anchors)]]
```

This gives a different pair each day and cycles through all 18 over ~9 days.

## Rules
- Use the founder's exact words from the GMP. Don't paraphrase or add commentary.
- Bold the principle name, then the description in normal text.
- Keep it to exactly 2 per day. Not 1, not 3.
- These are NOT motivational quotes. They are his own operating principles designed to maintain emotional stability and clarity.
