# Final Bot Project

Шаблон финального Telegram-бота для курса **Python для автоматизации рутины**.

## Возможности

- Команды `/start`, `/help`, `/about`, `/stats`
- Главное меню с кнопками
- Сохранение пользователей в SQLite
- Логирование действий пользователей
- Безопасное хранение токена через `.env`
- Структура проекта, готовая для GitHub и деплоя

## Структура проекта

```text
final_bot/
├── bot.py
├── config.py
├── database.py
├── handlers.py
├── keyboards.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Установка

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

macOS / Linux:

```bash
source venv/bin/activate
```

Установка библиотек:

```bash
pip install -r requirements.txt
```

## Настройка

Создайте файл `.env` на основе `.env.example`:

```env
BOT_TOKEN=ваш_токен_от_BotFather
ADMIN_ID=ваш_telegram_id
OPENAI_API_KEY=если_нужен
```

## Запуск

```bash
python bot.py
```

## Деплой

Для учебного проекта можно использовать polling и команду запуска:

```bash
python bot.py
```

На сервере нужно добавить переменные окружения:

- `BOT_TOKEN`
- `ADMIN_ID`
- `OPENAI_API_KEY`, если используется AI

## Что можно добавить

- Прием заявок
- Напоминания
- AI-ответы
- Админ-панель
- Экспорт в Google Sheets
- PostgreSQL вместо SQLite
- Webhook вместо polling
