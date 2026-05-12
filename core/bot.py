from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters
)

from core.config import BOT_TOKEN
from handlers.start_handler import start
from handlers.showMenu_handler import showMenu
from handlers.message_handler import handle_message


def create_bot():

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("showMenu",showMenu))
    
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message
        )
    )

    return app