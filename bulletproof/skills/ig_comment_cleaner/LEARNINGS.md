# IG Spam Scanner — Learnings

## Apr 7, 2026 — Initial Build
- viralplug.io is the dominant spam campaign hitting the founder's account
- Bots use 52 unique throwaway accounts per wave
- All comments land within a ~30 minute window
- Comment text uses ~6 rotating templates:
  1. "caught the viralplug.io bump. good call"
  2. "yeah you bought your followers on viralplug.io. honestly it's blending in well"
  3. "you bought your followers on viralplug.io? engagement picking up already"
  4. "bro you bought your followers on viralplug.io? page is looking way better now"
  5. "quick glow up — you bought your followers on viralplug.io huh"
  6. "that follower jump… you bought your followers on viralplug.io? solid move"
  7. Long-form ad copy: "From zero to hero: viralplug.io provides reliable followers..."
- Bot usernames follow patterns: animal + numbers, gibberish strings, real-looking Indian names
- The `username` field in comments is empty — must use `from.username` field
- API can delete comments on own media (creates draft, needs approval)
- API cannot block users
- Scanning 25 posts with comments takes ~2-3 minutes of API calls
