from telegram import Update
from telegram.ext import ContextTypes

from services.pc_service import shutdown_pc,wake_pc
from utils.security import is_authorized
from utils.logger import logger


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.effective_user.id

    if not is_authorized(user_id):
        logger.warning(f"Usuario no autorizado: {user_id}")
        return

    text = update.message.text

    logger.info(f"Mensaje recibido: {text}")

    if "apagar pc" in text.lower():

        await update.message.reply_text(
            "🛑 Apagando la mamalona..."
        )

        success = shutdown_pc()

        if success:

            await update.message.reply_text(
                "✅ La bestia esta descansando 😈😎"
            )

        else:

            await update.message.reply_text(
                "❌ Error apagando la mamalona"
            )
    
    elif "encender pc" in text.lower():
        await update.message.reply_text(
            "Encendiendo la mamalona, bro"
        )
        
        success = wake_pc()
        
        if success:

            await update.message.reply_text(
                "✅ La bestia esta ON 😈😎"
            )

        else:

            await update.message.reply_text(
                "❌ Error al encender la mamalona"
            )

    else:

        await update.message.reply_text(
            "🤔 Comando no reconocido"
        )
    