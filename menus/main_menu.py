from telegram import ReplyKeyboardMarkup

def get_main_menu():
    keyboard = [
        ["💻 Encender PC", "🛑 Apagar PC"],
        ["📊 Estado", "⚙️ Ayuda"]
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )