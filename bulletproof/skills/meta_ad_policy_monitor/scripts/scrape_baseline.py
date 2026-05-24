"""
Scrape all Meta advertising policy pages and store baseline content + hashes.
Uses browser since Meta pages are JS-rendered.
"""
import asyncio
import json
import hashlib
import os
from datetime import datetime, timezone

from sdk.utils.browser import get_browser, close_browser

PAGES_FILE = "[skill-reference]
BASELINE_DIR = "[skill-reference]
STATE_FILE = "[skill-reference]

os.makedirs(BASELINE_DIR, exist_ok=True)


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
    await asyncio.sleep(2)  # Wait for JS render
    
    # Extract main content text using JS
    content = await browser.page.evaluate("""
        () => {
            const main = document.querySelector('main') || document.querySelector('[role="main"]') || document.body;
            const clone = main.cloneNode(true);
            clone.querySelectorAll('nav, footer, header, [role="navigation"], style').forEach(el => el.remove());
            return clone.innerText || '';
        }
    """)
    return normalize_content(content)


async def main():
    with open(PAGES_FILE) as f:
        config = json.load(f)
    
    pages = config["ad_standards_pages"]
    browser = await get_browser("meta-scrape", timeout_seconds=600)
    
    state = {
        "last_scrape": datetime.now(timezone.utc).isoformat(),
        "pages": {}
    }
    
    total = len(pages)
    for i, page in enumerate(pages):
        url = page["url"]
        slug = page["slug"]
        
        print(f"[{i+1}/{total}] Scraping: {slug}")
        try:
            content = await extract_page_content(browser, url)
            content_hash = hashlib.sha256(content.encode()).hexdigest()
            
            # Save content to file
            filepath = os.path.join(BASELINE_DIR, f"{slug}.txt")
            with open(filepath, "w") as f:
                f.write(content)
            
            state["pages"][slug] = {
                "url": url,
                "category": page["category"],
                "hash": content_hash,
                "content_length": len(content),
                "last_scraped": datetime.now(timezone.utc).isoformat()
            }
            
            print(f"  ✓ {len(content)} chars, hash: {content_hash[:12]}...")
        except Exception as e:
            print(f"  ✗ Error: {e}")
            state["pages"][slug] = {
                "url": url,
                "category": page["category"],
                "hash": None,
                "error": str(e),
                "last_scraped": datetime.now(timezone.utc).isoformat()
            }
    
    # Save state
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)
    
    await close_browser("meta-scrape")
    
    print(f"\n✅ Baseline complete! Scraped {total} pages.")
    print(f"State saved to {STATE_FILE}")
    
    # Summary
    success = sum(1 for p in state["pages"].values() if p.get("hash"))
    failed = sum(1 for p in state["pages"].values() if not p.get("hash"))
    print(f"Success: {success}, Failed: {failed}")


asyncio.run(main())
