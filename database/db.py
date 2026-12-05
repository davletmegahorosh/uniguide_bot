import aiosqlite
from datetime import datetime
from config.settings import DB_PATH


async def init_db():
    """Создание таблиц при запуске бота."""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                request_count INTEGER DEFAULT 0
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS ratings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                rating INTEGER,
                created_at TEXT
            )
        """)
        await db.commit()


async def register_user(user_id: int, username: str | None):
    """Добавляет пользователя в БД, если его еще нет."""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT OR IGNORE INTO users (user_id, username, request_count) VALUES (?, ?, 0)",
            (user_id, username)
        )
        await db.commit()


async def increment_request_count(user_id: int, username: str | None) -> int:
    """Увеличивает счетчик запросов на 1 и возвращает актуальное число запросов."""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT OR IGNORE INTO users (user_id, username, request_count) VALUES (?, ?, 0)",
            (user_id, username)
        )
        await db.execute(
            "UPDATE users SET request_count = request_count + 1, username = ? WHERE user_id = ?",
            (username, user_id)
        )
        await db.commit()

        async with db.execute(
            "SELECT request_count FROM users WHERE user_id = ?", (user_id,)
        ) as cursor:
            row = await cursor.fetchone()
            return row[0] if row else 1


async def add_rating(user_id: int, rating: int):
    """Сохраняет оценку работы бота в отдельную таблицу ratings."""
    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT INTO ratings (user_id, rating, created_at) VALUES (?, ?, ?)",
            (user_id, rating, current_date)
        )
        await db.commit()

