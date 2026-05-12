from telegram import Update
from telegram.ext import ContextTypes

from menus.main_menu import get_main_menu
from utils.security import is_authorized
from utils.logger import logger

async def showMenu(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.effective_user.id

    if not is_authorized(user_id):
        logger.warning(f"Usuario NO autorizado: {user_id}")
        return

    await update.message.reply_text(
        "Estos es lo que puedes realizar.",
        reply_markup=get_main_menu()
    )
