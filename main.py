import json
import os
import time
import urllib.request
import urllib.parse
import sqlite3

def api(method, **data):
    token = os.environ["BOT_TOKEN"]
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/{method}",
        json.dumps(data).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=40) as response:
        result = json.load(response)
    if not result["ok"]:
        raise RuntimeError("Telegram API error")
    return result["result"]

def run(handler):
    offset = 0
    while True:
        try:
            updates = api("getUpdates", offset=offset, timeout=25)
            for update in updates:
                offset = update["update_id"] + 1
                msg = update.get("message", {})
                if msg.get("chat", {}).get("type") != "private":
                    continue
                chat = msg["chat"]["id"]
                try:
                    reply = handler(chat, msg.get("text", ""))
                    api("sendMessage", chat_id=chat, text=reply[:4000])
                except Exception:
                    api("sendMessage", chat_id=chat, text="Request failed. Please retry.")
        except (OSError, RuntimeError, ValueError):
            time.sleep(3)

def format_results(data):
    rows = []
    for item in data.get("results", [])[:5]:
        name = item.get("trackName", "Unknown")
        artist = item.get("artistName", "Unknown")
        link = item.get("trackViewUrl", "")
        rows.append(f"{name} — {artist}\n{link}")
    return "\n\n".join(rows) or "No tracks found."

def search(query):
    url = "https://itunes.apple.com/search?" + urllib.parse.urlencode({"term":query,"entity":"song","limit":5})
    with urllib.request.urlopen(url,timeout=15) as response:
        return format_results(json.load(response))

def handle(chat,text):
    text=text.strip()
    if text=="/start":
        return "Send a song title or artist, or use /find title. I return official store links, not downloads."
    query=text.removeprefix("/find ").strip()
    if not query or query.startswith("/") or len(query)>120:
        return "Send a song title or artist (up to 120 characters). Audio recognition is not implemented."
    return search(query)

if __name__ == "__main__":
    run(handle)
