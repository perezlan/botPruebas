import subprocess

from core.config import PC_HOST, PC_USER, PC_PASSWORD,PC_MAC,WAKEONLAN
from utils.logger import logger


def shutdown_pc():
    command = [
        "sshpass",
        "-p",
        PC_PASSWORD,
        "ssh",
        "-o",
        "StrictHostKeyChecking=no",
        f"{PC_USER}@{PC_HOST}",
        "shutdown /s /t 0"
    ]

    try:
        subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True
        )

        logger.info("Comando de apagado enviado correctamente")
        return True

    except subprocess.CalledProcessError as e:
        logger.error(f"Error apagando PC: {e.stderr}")
        return False

import subprocess

def wake_pc():

    try:

        subprocess.run(
            [
                f"{WAKEONLAN}",
                f"{PC_MAC}"
            ],
            check=True
        )

        return True

    except Exception as e:

        print(e)
        return False