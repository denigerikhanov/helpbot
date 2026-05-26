"""
handlers.py

Файл содержит обработчики команд и сообщений Telegram-бота.
Команда = функция, которая вызывается при сообщении пользователя.
"""

from telegram import Update
from telegram.ext import ContextTypes

from database import save_user, log_action, get_stats
from keyboards import main_menu


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start."""
    user = update.effective_user

    # Сохраняем пользователя в базу
    save_user(
        telegram_id=user.id,
        username=user.username,
        first_name=user.first_name
    )

    # Записываем действие в логи
    log_action(user.id, "start")

    await update.message.reply_text(
        "Привет! Я финальный бот-помощник 🤖\n\n"
        "Этот шаблон можно адаптировать под заявки, напоминания, "
        "AI-консультанта или другой проект.",
        reply_markup=main_menu()
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /help."""
    user = update.effective_user
    log_action(user.id, "help")

    await update.message.reply_text(
        "Доступные команды:\n"
        "/start — запустить бота\n"
        "/help — помощь\n"
        "/about — информация о проекте\n"
        "/stats — статистика\n\n"
        "Для финального проекта добавьте сюда свои функции."
    )


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Краткое описание проекта."""
    user = update.effective_user
    log_action(user.id, "about")

    await update.message.reply_text(
        "📌 Финальный проект курса\n\n"
        "Цель: показать, что бот решает реальную задачу, "
        "имеет понятную структуру, хранит данные и готов к запуску на сервере."
    )


async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Показывает простую статистику проекта."""
    user = update.effective_user
    log_action(user.id, "stats")

    users_count, actions_count = get_stats()

    await update.message.reply_text(
        f"📊 Статистика:\n"
        f"Пользователей: {users_count}\n"
        f"Действий: {actions_count}"
    )


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обрабатывает обычные текстовые сообщения и кнопки меню."""
    user = update.effective_user
    text = update.message.text

    log_action(user.id, f"text: {text}")

    if text == "ℹ️ О проекте":
        await about(update, context)
    elif text == "📊 Статистика":
        await stats(update, context)
    elif text == "❓ Помощь":
        await help_command(update, context)
    else:
        await update.message.reply_text(
            "Я получил ваше сообщение. "
            "В финальном проекте здесь может быть логика заявок, напоминаний или AI-ответов."
        )
