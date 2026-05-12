import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

PC_HOST = os.getenv("PC_HOST")
PC_USER = os.getenv("PC_USER")
PC_PASSWORD = os.getenv("PC_PASSWORD")
PC_MAC = os.getenv("PC_MAC")
WAKEONLAN = os.getenv("WAKEONLAN")



if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN no encontrado en .env")

if not CHAT_ID:
    raise ValueError("CHAT_ID no encontrado en .env")