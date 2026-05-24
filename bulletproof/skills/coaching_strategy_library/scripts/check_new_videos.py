"""
Check a high-level coaching mentor's YouTube channel for new videos.
Uses the SDK YouTube integration.
Stores last checked video IDs in a state file.
"""
import json
import os
import asyncio
from datetime import datetime

STATE_FILE = "[skill-reference]
CHANNEL_ID = "UCyJXKCVPnVftyHnpwElb9aw"

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            return json.load(f)
    return {"known_video_ids": [], "last_check": None}

def save_state(state):
    state["last_check"] = datetime.now().isoformat()
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

async def get_recent_videos():
    """Get recent videos from Taki's channel via YouTube API."""
    from sdk.tools.composio_youtube import composio_youtube_list_channel_videos
    
    result = await composio_youtube_list_channel_videos(
        channelId=CHANNEL_ID,
        maxResults=10,
        part="snippet,contentDetails"
    )
    
    videos = []
    content = result.get("content", result.get("data", {}))
    if isinstance(content, str):
        content = json.loads(content)
    data = content.get("data", content)
    if isinstance(data, str):
        data = json.loads(data)
    response = data.get("response_data", data)
    if isinstance(response, str):
        response = json.loads(response)
    
    items = response.get("items", [])
    
    for item in items:
        snippet = item.get("snippet", {})
        resource_id = snippet.get("resourceId", {})
        video_id = resource_id.get("videoId", "")
        title = snippet.get("title", "")
        published = snippet.get("publishedAt", "")
        description = snippet.get("description", "")
        
        if video_id:
            videos.append({
                "video_id": video_id,
                "title": title,
                "published": published,
                "description": description[:500],
                "url": f"https://www.youtube.com/watch?v={video_id}"
            })
    
    return videos

async def check_for_new_videos():
    """Check for new videos and return any new ones found."""
    state = load_state()
    known_ids = set(state.get("known_video_ids", []))
    
    videos = await get_recent_videos()
    
    new_videos = []
    for video in videos:
        if video["video_id"] not in known_ids:
            new_videos.append(video)
            known_ids.add(video["video_id"])
    
    # Update state
    state["known_video_ids"] = list(known_ids)
    save_state(state)
    
    return new_videos

if __name__ == "__main__":
    new = asyncio.run(check_for_new_videos())
    if new:
        print(f"Found {len(new)} new video(s):")
        for v in new:
            print(f"  - {v['title']} ({v['url']}) published {v['published']}")
    else:
        print("No new videos found.")
