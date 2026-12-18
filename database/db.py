import aiosqlite
from database import queries

path_db = "database/bot.db"

async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_books)
        await conn.execute(queries.table_books_detail)
        await conn.commit()
    print("База данных подключена")

async def add_book(name, author, book_id, genre):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_book, (name, author, book_id))
        await conn.execute(queries.insert_book_detail, (genre, book_id))
        await conn.commit()


async def get_books_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_books)
        books = await cursor.fetchall()
    return books