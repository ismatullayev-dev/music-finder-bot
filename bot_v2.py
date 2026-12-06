from service import Music
from handlers import commands
from telegram_client import run
if __name__ == "__main__":
    run(commands(Music()))
