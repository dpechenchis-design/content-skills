"""
Weekly Idea Archive Review
Runs Monday 5:30am ET after daily recap.
Pulls current business context, re-scores ideas, surfaces top 3-5 for the week.
"""
import asyncio
from datetime import datetime
from sdk.tools.gdrive import gdrive_google_sheets_read, gdrive_google_sheets_write

SHEET_ID = "1br1WxRRzIxM-3yZjrSrfJfcjaJRf-nTaCB91jBqcT_Q"
TODAY = datetime.now().strftime("%Y-%m-%d")


async def main():
    # Read current archive
    result = await gdrive_google_sheets_read(
        unified_uri=SHEET_ID,
        range="A1:J50"
    )
    print("=== CURRENT ARCHIVE ===")
    print(result.get("data", "Empty"))
    print(f"\n=== Review Date: {TODAY} ===")
    print("Ready for evaluation against current business stats.")
    print("Agent should: read daily recap, check current condition, re-score actionable ideas.")


if __name__ == "__main__":
    asyncio.run(main())
