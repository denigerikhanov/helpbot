"""
keyboards.py

Файл для кнопок и клавиатур.
Так интерфейс бота не смешивается с логикой обработчиков.
"""

from telegram import ReplyKeyboardMarkup


def main_menu():
    """Главное меню бота."""
    keyboard = [
        ["ℹ️ О проекте", "📊 Статистика"],
        ["❓ Помощь"]
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True,
        one_time_keyboard=False
    )
