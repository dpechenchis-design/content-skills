"""
Condition script for testimonial scanner cron.
Checks #fireflies Slack channel for new Boardroom Business Call or Initiation call posts
that haven't been processed yet.

Exit 0 = new calls found (run the cron)
Exit 1 = nothing new (skip)
"""
import os
import sys
import json
import re
from datetime import datetime, timedelta, timezone

SLACK_ROOT = os.environ.get("SLACK_ROOT", "")
PROCESSED_FILE = "/work/data/testimonial_scanner/processed_meetings.json"
MEETING_IDS_FILE = "/work/data/testimonial_scanner/pending_meetings.json"

def load_processed():
    try:
        with open(PROCESSED_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def get_fireflies_log_content():
    """Read current month's fireflies channel log."""
    now = datetime.now(timezone.utc)
    content = ""
    # Check current month and previous month (in case of month boundary)
    for delta in [0, -1]:
        dt = now + timedelta(days=delta * 30)
        path = os.path.join(SLACK_ROOT, "fireflies", dt.strftime("%Y-%m") + ".log")
        if os.path.exists(path):
            with open(path) as f:
                content += f.read() + "\n"
    return content

def extract_call_posts(content):
    """Extract Boardroom Business Call and Initiation call posts from log."""
    calls = []
    # Pattern: match meeting ID and title from Fireflies URL
    pattern = r'\[(\d+\.\d+)\].*?fireflies\.ai/view/([A-Z0-9]+)\|(.*?)>'
    
    for match in re.finditer(pattern, content):
        ts = match.group(1)
        meeting_id = match.group(2)
        title = match.group(3).strip()
        
        # Only process Boardroom Business Calls and Initiation calls
        if "Boardroom Business Call" in title or "BOARDROOM INITIATION" in title:
            calls.append({
                "slack_ts": ts,
                "meeting_id": meeting_id,
                "title": title
            })
    
    return calls

def main():
    processed = load_processed()
    content = get_fireflies_log_content()
    calls = extract_call_posts(content)
    
    # Deduplicate by meeting_id (same call can appear in overlapping month logs)
    seen = set()
    unique_calls = []
    for c in calls:
        if c["meeting_id"] not in seen:
            seen.add(c["meeting_id"])
            unique_calls.append(c)
    calls = unique_calls
    
    # Find unprocessed calls
    pending = [c for c in calls if c["meeting_id"] not in processed]
    
    if not pending:
        print("No new Boardroom/Initiation calls to process.")
        sys.exit(1)
    
    print(f"Found {len(pending)} new call(s) to process:")
    for c in pending:
        print(f"  - {c['title']} (ID: {c['meeting_id']})")
    
    # Save pending meetings for the agent to pick up
    with open(MEETING_IDS_FILE, "w") as f:
        json.dump(pending, f, indent=2)
    
    sys.exit(0)

if __name__ == "__main__":
    main()
