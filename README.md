# Music Finder — v2.0
Portfolio project based on Ismatullayev Kamronbek's original idea.

## Features
Track and artist search, cached results, error recovery and official music links. Commands: /start, /find query. No unauthorized downloads.

## Architecture
bot_v2.py, config.py, handlers.py, models.py, music_api.py, service.py, telegram_client.py, test_v2.py. Configuration, transport, command handlers, business logic and tests are separated. The original demo entry point is retained.

## Setup
Python 3.10+.
Install dependencies: `pip install -r requirements.txt`.
Set the BOT_TOKEN environment variable using a token from BotFather. Never commit credentials.
Run `python bot_v2.py`.
Run offline tests: `python -m unittest discover -v`.

This is a demo; live Telegram connectivity requires a token and network access.
