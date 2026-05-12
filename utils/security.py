from core.config import CHAT_ID
from utils.logger import logger

def is_authorized(user_id: int) -> bool:
    logger.info(f"Intento de acceso de: {user_id}")
    
    return str(user_id) == str(CHAT_ID)