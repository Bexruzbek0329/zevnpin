# Telegram Donate Mini App

Telegram ichida ishlaydigan in-game top-up (PUBG Mobile, Mobile Legends, Free Fire) tizimi.

## Arxitektura

- `bot/` - faqat `/start` komandasi va WebApp tugmasi
- `backend/` - FastAPI REST API, SQLite, mock payment
- `frontend/` - Telegram Mini App UI
- `database/` - SQLite fayl saqlanadigan papka

## Tez ishga tushirish

1. Virtual muhit yarating va aktiv qiling.
2. `pip install -r requirements.txt`
3. `.env.example` faylidan nusxa olib `.env` yarating.
4. `uvicorn backend.main:app --reload`
5. Boshqa terminalda `py -m bot.main`
6. Telegram botga `/start` yuboring va Mini App'ni oching.

## Eslatma

- Telegram Mini App URL'i HTTPS bo‘lishi kerak.
- Lokal test uchun `ngrok http 8000` yoki shunga o‘xshash tunnel ishlating.
- Production holatda `Telegram initData` imzosini backendda tekshirish tavsiya qilinadi.
