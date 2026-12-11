import aiosqlite
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent / "tasks.db"


async def initialize_database():
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                status TEXT NOT NULL
            )
        """)

        cursor = await db.execute("SELECT COUNT(*) FROM tasks")
        count = (await cursor.fetchone())[0]

        if count == 0:
            await db.executemany(
                "INSERT INTO tasks (title, status) VALUES (?, ?)",
                [
                    ("Complete Activity 4", "pending"),
                    ("Learn FastAPI routers", "completed"),
                    ("Practise async database operations", "pending")
                ]
            )

        await db.commit()


async def get_all_tasks():
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row

        async with db.execute(
            "SELECT id, title, status FROM tasks"
        ) as cursor:
            rows = await cursor.fetchall()

        return [dict(row) for row in rows]
