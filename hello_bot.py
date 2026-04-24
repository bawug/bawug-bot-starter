"""Append a timestamped hello line to the test wiki sandbox.

Run with:  uv run python hello_bot.py
"""

from datetime import datetime, timezone

import pywikibot

SANDBOX_TITLE = "Wikipedia:Sandbox"
EDIT_SUMMARY = "bawug-bot-starter hello edit (workshop demo)"


def main() -> None:
    site = pywikibot.Site()
    site.login()

    page = pywikibot.Page(site, SANDBOX_TITLE)
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    addition = f"\n\nHello from bawug-bot-starter at {timestamp}. ~~~~"

    page.text = page.text + addition
    page.save(summary=EDIT_SUMMARY, minor=False, botflag=False)

    print(f"Edited {page.full_url()}")


if __name__ == "__main__":
    main()
