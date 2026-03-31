from telegram import KeyboardButton, ReplyKeyboardMarkup, Update, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

from bot.config import settings


async def start(update: Update, _: ContextTypes.DEFAULT_TYPE) -> None:
    """Send one button that opens the Telegram Mini App."""
    button = KeyboardButton(
        text="Mini Appni ochish",
        web_app=WebAppInfo(url=settings.web_app_url),
    )
    keyboard = ReplyKeyboardMarkup([[button]], resize_keyboard=True)

    await update.message.reply_text(
        "Donate tizimini ishga tushirish uchun quyidagi tugmadan foydalaning.",
        reply_markup=keyboard,
    )


def main() -> None:
    """Run minimal bot with only /start command."""
    if settings.bot_token == "CHANGE_ME":
        raise RuntimeError("BOT_TOKEN ni .env faylida to‘ldiring")

    application = Application.builder().token(settings.bot_token).build()
    application.add_handler(CommandHandler("start", start))
    application.run_polling()


if __name__ == "__main__":
    main()
