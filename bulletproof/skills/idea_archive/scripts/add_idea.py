"""
Add a new idea to the Idea Archive Google Sheet.

Usage:
    from skills.idea_archive.scripts.add_idea import add_idea
    await add_idea(
        name="My Idea",
        description="What it does in 1-2 sentences.",
        source="DM thread (Apr 5)",
        category="Marketing",  # content, funnel, ops, client delivery, product, marketing
        bottleneck="What problem it solves",
        impact="High",  # High, Medium, Low
        notes="Any extra context."
    )
"""
import asyncio
import csv
import io
from datetime import datetime
from sdk.tools.gdrive import gdrive_google_sheets_read, gdrive_google_sheets_write

SHEET_ID = "1br1WxRRzIxM-3yZjrSrfJfcjaJRf-nTaCB91jBqcT_Q"


async def add_idea(
    name: str,
    description: str,
    source: str,
    category: str,
    bottleneck: str,
    impact: str = "Medium",
    notes: str = "",
):
    """Add a single idea to the archive."""
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Find next empty row
    result = await gdrive_google_sheets_read(
        unified_uri=SHEET_ID,
        range="Sheet1!A:A",
    )
    
    # Count rows from the data
    data = result.get("data", "")
    row_count = result.get("row_count", 0)
    next_row = row_count + 1
    
    # Build CSV row
    row = [name, description, source, category, bottleneck, impact, "New", today, "", notes]
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(row)
    csv_str = output.getvalue()
    
    # Write to next row
    write_result = await gdrive_google_sheets_write(
        unified_uri=SHEET_ID,
        values_csv=csv_str,
        range=f"Sheet1!A{next_row}",
    )
    
    if write_result.get("error"):
        return {"success": False, "error": write_result["error"]}
    
    return {
        "success": True,
        "row": next_row,
        "idea": name,
        "message": f"Added '{name}' to Idea Archive at row {next_row}."
    }


if __name__ == "__main__":
    # Test
    asyncio.run(add_idea(
        name="Test Idea",
        description="This is a test.",
        source="Test",
        category="Ops",
        bottleneck="Testing",
    ))
