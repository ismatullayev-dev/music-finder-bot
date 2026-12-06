# music-finder-bot

AI-assisted Python learning project for Ismatullayev Kamronbek.

Search by track title or artist with iTunes Search API; returns official store links, not downloads. Audio recognition is not yet implemented.

## Run
Python 3.10+, no external packages. Create a bot with BotFather and set BOT_TOKEN as an environment variable. Never commit tokens.

```bash
python main.py
```

## Tests
```bash
python -m unittest -v
```

Live Telegram integration requires your own token and internet; unit tests run offline.
