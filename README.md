# Musiqa qidirish boti — V2.0

Ismatullayev Kamronbekning dastlabki loyiha g‘oyasi asosida qayta tiklangan amaliy loyiha.

## Imkoniyatlar
Musiqa nomi va ijrochini qidirish, natijalarni vaqtincha saqlash, xatolarni boshqarish va rasmiy musiqa havolalarini ko‘rsatish. Ruxsatsiz yuklab olish yo‘q.

Buyruqlar: /start, /find query.

## Fayllar tuzilishi
bot_v2.py, config.py, handlers.py, models.py, music_api.py, service.py, telegram_client.py, test_v2.py.

Sozlamalar, ulanish, buyruqlar, asosiy mantiq va testlar alohida fayllarda. Avvalgi dastur saqlangan.

## Ishga tushirish
Python 3.10+.
```bash
pip install -r requirements.txt
```
BotFather bergan tokenni BOT_TOKEN muhit o‘zgaruvchisida sozlang. Tokenni GitHub’ga yuklamang.
```bash
python bot_v2.py
python -m unittest discover -v
```

Ishlaydigan Telegram bot uchun token va internet kerak.
