from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from database import db


router_commands = Router()

@router_commands.message(Command(commands=["start"]))
async def start_handler(message: Message):
    await message.answer("Привет. Что ты хочешь сделать?") 

@router_commands.message(Command("books"))
async def get_books(message: Message):
    books = await db.get_books_db()

    if not books:
        await message.answer("Каталог книг пуст!")
        return

    for book_id, name, author, genre in books:
        await message.answer(
            f"Номер книги - {book_id}\n"
            f"Название - {name}\n"
            f"Автор - {author}\n"
            f"Жанр - {genre}"
        )