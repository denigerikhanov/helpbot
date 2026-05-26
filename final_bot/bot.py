"""
bot.py

Точка входа в приложение.
Этот файл запускает Telegram-бота, подключает обработчики и базу данных.
"""

import logging

from telegram.ext import Application, CommandHandler, MessageHandler, filters

from config import BOT_TOKEN, validate_config
from database import init_db
from handlers import start, help_command, about, stats, handle_text


# Настраиваем базовые логи, чтобы видеть ошибки и события в консоли/на сервере
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logger = logging.getLogger(__name__)


def main():
    """Главная функция запуска бота."""

    # Проверяем, что BOT_TOKEN указан в .env
    if not validate_config():
        return

    # Создаем таблицы базы данных при старте проекта
    init_db()

    # Создаем приложение Telegram-бота
    app = Application.builder().token(BOT_TOKEN).build()

    # Регистрируем команды
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(CommandHandler("stats", stats))

    # Регистрируем обработчик обычного текста и кнопок меню
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    logger.info("Бот запущен...")

    # Запускаем polling. Для учебного курса это самый простой способ запуска.
    app.run_polling()


if __name__ == "__main__":
    main()
