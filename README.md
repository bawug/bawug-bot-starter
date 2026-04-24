# bawug-bot-starter

A minimal **Wikimedia bot** in Python using [Pywikibot](https://www.mediawiki.org/wiki/Manual:Pywikibot). It reads and edits a sandbox page on the [test wiki](https://test.wikipedia.org).

## What is a "bot"?

A bot is an automated process — typically a script running on your laptop, a server, or [Toolforge](https://wikitech.wikimedia.org/wiki/Portal:Toolforge) — that uses the [MediaWiki Action API](https://www.mediawiki.org/wiki/API:Main_page) to read and edit pages on behalf of a registered user account.

Wikipedia bots do things like:

- Fix broken links and citation formatting
- Archive talk page discussions
- Cross-post deletion notices
- Generate maintenance lists (e.g. [WikiProject Women in Red red lists](https://en.wikipedia.org/wiki/Wikipedia:WikiProject_Women_in_Red))

## Requirements

- A generally sane command line development environment.
- [uv](https://docs.astral.sh/uv/)

## Setup

You also need a wiki account and a [bot password](https://www.mediawiki.org/wiki/Manual:Bot_passwords).

1. Create an account on <https://test.wikipedia.org>.
2. Visit [`Special:BotPasswords`](https://test.wikipedia.org/w/index.php?title=Special:BotPasswords) and create a new bot password. Grant it *Edit existing pages* and *Create, edit, and move pages*.
3. Copy `user-config.py.example` to `user-config.py` and fill in your username.
4. Copy `user-password.py.example` to `user-password.py` and fill in the bot password credentials. **Do not commit this file** — it is in `.gitignore` so it won't be committed automatically.

## Run

```bash
python hello_bot.py
```

This will append a timestamped "hello" line to [Wikipedia:Sandbox on test.wikipedia.org](https://test.wikipedia.org/wiki/Wikipedia:Sandbox).

## Going further

- Read the [Pywikibot quick start](https://www.mediawiki.org/wiki/Manual:Pywikibot/Quick_start_guide).
- Browse the [Pywikibot scripts gallery](https://doc.wikimedia.org/pywikibot/master/scripts/) for full-featured examples.
- Before running a bot on a real wiki, **read the [bot policy](https://en.wikipedia.org/wiki/Wikipedia:Bot_policy)** and request approval at [Wikipedia:Bots/Requests for approval](https://en.wikipedia.org/wiki/Wikipedia:Bots/Requests_for_approval).
