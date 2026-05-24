---
name: ig_comment_cleaner
description: "Use when the IG spam scanner cron fires or the founder asks to clean up Instagram spam comments. DO NOT trigger for general Instagram content creation, posting, or non-spam comment management."
---

## Instagram Spam Comment Scanner

Automated system to detect and remove spam comments from @bulletproof.the founder's Instagram posts.

## When to Use
- Cron `/instagram/spam-scanner` runs this every 4 hours
- the founder asks to clean up spam comments manually
- New spam wave detected

## Key Details
- **the founder's IG ID:** `17841401081863829`
- **DM Channel:** `[your-dm-channel]`
- **API Fields for comments:** `id,text,username,timestamp,from,hidden`
- The `from` field contains the commenter's `username` and `id`

## Spam Detection Patterns

### Known Spam Domains
- viralplug.io
- (add new domains as discovered)

### Seasonal Promo Codes Used by Bots
These are injected into spam comment copy — watch for rotations:
- `EASTER20` (April 2026)
- `BFCM`, `NEW25` (expected seasonal variants)

### Keyword Patterns (case-insensitive match)
```
viralplug
bought your followers
buy followers
fake followers
follower bump
follower jump
glow up —
instant followers
reliable followers
genuine followers
affordable followers
top—quality followers
secure followers
social game
influencer status
online status
supercharge your account
revolutionize your social
craving more interactions
elevate your online
amp up your social
from zero to hero
```

### Bot Behavior Patterns
- Multiple near-identical comments within minutes
- Account names with random numbers (e.g., elephant.6451433, zebra.48845592)
- Animal + numbers pattern (generated usernames) — confirmed: elephant, zebra, panda, koala, dinosaur, squirrel, sheep, wolf
- Gibberish usernames (e.g., sssd.ddddfffdfgfgg, vdivdhdvhdbhshshjsbs)
- "Shame-bait" variant: "you bought your followers on viralplug.io?" — designed to look like organic commentary, not obvious promo spam

## Process

### 1. Scan Posts
```python
from sdk.tools.composio_instagram import (
    composio_instagram_get_ig_user_media,
    composio_instagram_get_ig_media_comments,
    composio_instagram_delete_comment,
)
import json

ig_id = '17841401081863829'

# Get last 25 posts
result = await composio_instagram_get_ig_user_media(ig_user_id=ig_id, limit=25)
content = result.get('content', result)
if isinstance(content, str):
    content = json.loads(content)
data = content.get('data', {})
posts = data.get('data', []) if isinstance(data, dict) else data
```

### 2. Check Comments
```python
# For each post
cr = await composio_instagram_get_ig_media_comments(
    ig_media_id=post_id, limit=50,
    fields="id,text,username,timestamp,from,hidden"
)
# Parse and check against SPAM_KEYWORDS
# Extract username from comment['from']['username']
```

### 3. Delete Spam
```python
# Create delete draft for each spam comment
dr = await composio_instagram_delete_comment(ig_comment_id=comment_id)
# Collect all draft_ids
```

### 4. Report to the founder
- If spam found: Send one permission_request message with ALL draft IDs
- Include count summary + affected posts
- Reply with clickable block list: `https://instagram.com/{username}`
- If no spam: Do nothing, don't message

## Important Notes
- Instagram API does NOT support blocking users — only deleting/hiding comments
- Each delete creates a draft requiring approval — batch ALL into one approval message
- Block list is for the founder to manually block via the app (tap link → block)
- Spam farms use throwaway accounts, so new bots appear constantly
- the founder should also add spam domains to IG Settings → Privacy → Hidden Words → Manual Filter

## First Scan Results (Apr 7, 2026)
- 52 spam comments found across 2 posts
- 52 unique bot accounts (all viralplug.io spam)
- All concentrated on most recent reels
- All comments posted within ~30 minute window
