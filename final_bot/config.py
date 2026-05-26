"""
config.py

Файл отвечает за загрузку настроек проекта.
Все секретные данные берем из .env, а не пишем прямо в коде.
"""

import os
from dotenv import load_dotenv

# Загружаем переменные из файла .env в переменные окружения
load_dotenv()

# Токен Telegram-бота, полученный у @BotFather
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Telegram ID администратора. Можно оставить пустым, если админ-функции не нужны.
ADMIN_ID = os.getenv("ADMIN_ID")

# Пример дополнительного ключа, если проект использует AI или внешний API
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


def validate_config() -> bool:
    """
    Проверяет, что обязательные настройки указаны.
    Возвращает True, если все хорошо, иначе False.
    """
    if not BOT_TOKEN:
        print("Ошибка: BOT_TOKEN не найден. Добавьте его в .env")
        return False
    return True
