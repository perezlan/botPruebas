from core.bot import create_bot
from utils.logger import logger

def main():

    logger.info("Iniciando bot...")

    app = create_bot()

    logger.info("Bot iniciado correctamente")

    app.run_polling()

if __name__ == "__main__":
    main()