"""
database.py

Файл отвечает за работу с SQLite.
В финальном проекте сюда можно добавить таблицы заявок,
напоминаний, пользователей или истории сообщений.
"""

import sqlite3
from datetime import datetime

DB_NAME = "final_bot.db"


def get_connection():
    """Создает подключение к базе данных."""
    return sqlite3.connect(DB_NAME)


def init_db():
    """Создает нужные таблицы, если их еще нет."""
    conn = get_connection()
    cursor = conn.cursor()

    # Таблица пользователей бота
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER UNIQUE NOT NULL,
            username TEXT,
            first_name TEXT,
            created_at TEXT NOT NULL
        )
    """)

    # Таблица логов действий. Полезна для отладки и аналитики.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS action_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER NOT NULL,
            action TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_user(telegram_id: int, username: str | None, first_name: str | None):
    """Сохраняет пользователя, если его еще нет в базе."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO users (telegram_id, username, first_name, created_at)
        VALUES (?, ?, ?, ?)
    """, (telegram_id, username, first_name, datetime.now().isoformat(timespec="seconds")))

    conn.commit()
    conn.close()


def log_action(telegram_id: int, action: str):
    """Записывает действие пользователя в таблицу логов."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO action_logs (telegram_id, action, created_at)
        VALUES (?, ?, ?)
    """, (telegram_id, action, datetime.now().isoformat(timespec="seconds")))

    conn.commit()
    conn.close()


def get_stats() -> tuple[int, int]:
    """Возвращает количество пользователей и действий."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users")
    users_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM action_logs")
    actions_count = cursor.fetchone()[0]

    conn.close()
    return users_count, actions_count
