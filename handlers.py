import asyncio,logging
def commands(service):
    async def start(u,c): await u.message.reply_text("Find legal music links with /find artist or song")
    async def find(u,c):
        try:
            tracks=await asyncio.to_thread(service.find," ".join(c.args))
            await u.message.reply_text("\n\n".join(t.format() for t in tracks) or "No results.",disable_web_page_preview=True)
        except ValueError as exc: await u.message.reply_text(str(exc))
        except Exception:
            logging.exception("Music lookup failed")
            await u.message.reply_text("Search unavailable. Try again later.")
    return {"start":start,"find":find}
