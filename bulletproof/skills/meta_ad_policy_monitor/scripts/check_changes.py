"""
Check all Meta advertising policy pages for changes against the stored baseline.
Outputs a JSON report of any changes found.
Run by the daily monitoring cron.
"""
import asyncio
import json
import hashlib
import os
import difflib
from datetime import datetime, timezone

from sdk.utils.browser import get_browser, close_browser

PAGES_FILE = "[skill-reference]
BASELINE_DIR = "[skill-reference]
STATE_FILE = "[skill-reference]
CHANGES_DIR = "[skill-reference]

os.makedirs(CHANGES_DIR, exist_ok=True)


def normalize_content(content: str) -> str:
    """
    Normalize scraped page content by removing CSS artifacts and display-only
    date strings that change frequently without reflecting real policy updates.
    This prevents false positives when Meta updates their site template or
    rotates CHANGE LOG display dates without changing actual policy text.
    
    Known false positive patterns:
    1. CSS @media fragments injected into DOM text (2026-04-01)
    2. CHANGE LOG display dates shifting by ~1 day (timezone/rendering artifact) (2026-04-02)
    """
    import re
    # Remove @media blocks (including 'and' conditions) with empty or whitespace-only bodies
    content = re.sub(r'@media\s*\([^)]*\)(?:\s*and\s*\([^)]*\))?\s*\{[^{}]*\}', '', content)
    # Remove standalone CSS rule blocks (e.g. .className{...})
    content = re.sub(r'\.[a-zA-Z0-9_-]+\{[^}]*\}', '', content)
    # Remove leftover curly brace clusters (CSS artifact remnants)
    content = re.sub(r'[\{\}]+', '', content)
    # Remove CHANGE LOG date entries — these are display-only dates that shift by ~1 day
    # due to timezone rendering differences. Real policy changes show up in the content body.
    # Pattern: 'Today', 'Jan 1, 2026', 'Dec 31, 2025', etc. immediately after CHANGE LOG
    content = re.sub(
        r'CHANGE LOG\s*(Today\s*)?(?:(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2},\s*\d{4}\s*)*',
        'CHANGE LOG',
        content
    )
    # Also strip any remaining standalone "Today" adjacent to dates
    content = re.sub(
        r'Today\s*(?:(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2},\s*\d{4}\s*)+',
        '',
        content
    )
    # Normalize whitespace
    content = re.sub(r'\s+', ' ', content).strip()
    return content


async def extract_page_content(browser, url: str) -> str:
    """Navigate to a page and extract its main text content (CSS-stripped)."""
    await browser.goto(url)
    await asyncio.sleep(2)
    
    content = await browser.page.evaluate("""
        () => {
            const main = document.querySelector('main') || document.querySelector('[role="main"]') || document.body;
            const clone = main.cloneNode(true);
            clone.querySelectorAll('nav, footer, header, [role="navigation"], style').forEach(el => el.remove());
            return clone.innerText || '';
        }
    """)
    return normalize_content(content)


def compute_diff(old_text: str, new_text: str) -> str:
    """Compute a unified diff between old and new text."""
    old_lines = old_text.splitlines(keepends=True)
    new_lines = new_text.splitlines(keepends=True)
    diff = difflib.unified_diff(old_lines, new_lines, fromfile="previous", tofile="current", lineterm="")
    return "\n".join(diff)


async def main():
    # Load config and state
    with open(PAGES_FILE) as f:
        config = json.load(f)
    
    with open(STATE_FILE) as f:
        state = json.load(f)
    
    pages = config["ad_standards_pages"]
    high_priority = set(config["high_priority_for_john"])
    
    browser = await get_browser("meta-check", timeout_seconds=600)
    
    changes = []
    errors = []
    total = len(pages)
    
    for i, page in enumerate(pages):
        url = page["url"]
        slug = page["slug"]
        
        print(f"[{i+1}/{total}] Checking: {slug}")
        
        try:
            new_content = await extract_page_content(browser, url)
            new_hash = hashlib.sha256(new_content.encode()).hexdigest()
            
            old_hash = state["pages"].get(slug, {}).get("hash")
            
            if old_hash and new_hash != old_hash:
                # Change detected!
                old_file = os.path.join(BASELINE_DIR, f"{slug}.txt")
                old_content = ""
                if os.path.exists(old_file):
                    with open(old_file) as f:
                        old_content = f.read()
                
                diff = compute_diff(old_content, new_content)
                
                change_record = {
                    "slug": slug,
                    "url": url,
                    "category": page["category"],
                    "is_high_priority": slug in high_priority,
                    "old_hash": old_hash,
                    "new_hash": new_hash,
                    "old_length": len(old_content),
                    "new_length": len(new_content),
                    "diff_preview": diff[:5000],
                    "detected_at": datetime.now(timezone.utc).isoformat()
                }
                changes.append(change_record)
                
                # Save full diff
                diff_file = os.path.join(CHANGES_DIR, f"{slug}_{datetime.now().strftime('%Y%m%d')}.diff")
                with open(diff_file, "w") as f:
                    f.write(diff)
                
                print(f"  ⚠️ CHANGED! Old hash: {old_hash[:12]}, New: {new_hash[:12]}")
            else:
                print(f"  ✓ No change")
            
            # Update baseline with new content
            filepath = os.path.join(BASELINE_DIR, f"{slug}.txt")
            with open(filepath, "w") as f:
                f.write(new_content)
            
            # Update state
            state["pages"][slug] = {
                "url": url,
                "category": page["category"],
                "hash": new_hash,
                "content_length": len(new_content),
                "last_scraped": datetime.now(timezone.utc).isoformat()
            }
            
        except Exception as e:
            print(f"  ✗ Error: {e}")
            errors.append({"slug": slug, "url": url, "error": str(e)})
    
    # Update state file
    state["last_scrape"] = datetime.now(timezone.utc).isoformat()
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)
    
    await close_browser("meta-check")
    
    # Write changes report
    report = {
        "check_time": datetime.now(timezone.utc).isoformat(),
        "total_pages": total,
        "changes_found": len(changes),
        "errors": len(errors),
        "changes": changes,
        "error_details": errors
    }
    
    report_file = os.path.join(CHANGES_DIR, f"report_{datetime.now().strftime('%Y%m%d')}.json")
    with open(report_file, "w") as f:
        json.dump(report, f, indent=2)
    
    print(f"\n{'='*60}")
    print(f"REPORT: {len(changes)} changes found, {len(errors)} errors")
    if changes:
        print(f"\nChanged pages:")
        for c in changes:
            priority = "🔴 HIGH PRIORITY" if c["is_high_priority"] else "🟡"
            print(f"  {priority} {c['slug']} ({c['category']})")
    
    # Output the report path for the agent cron to pick up
    print(f"\nREPORT_FILE={report_file}")
    return report


asyncio.run(main())
