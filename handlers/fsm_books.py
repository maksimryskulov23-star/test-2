from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database import db


router_fsm = Router()

class AddBook(StatesGroup):
    name = State()
    author = State()
    genre = State()
    book_id = State()


@router_fsm.message(Command("add_book"))
async def start_fsm(message: Message, state: FSMContext):
    await message.answer("Введите номер книги:")
    await state.set_state(AddBook.book_id)

@router_fsm.message(AddBook.book_id)
async def add_book_id(message: Message, state: FSMContext):
    if not message.text or not message.text.isdecimal():
        await message.answer("Введите номер книги  числом!")
        return

    await state.update_data(book_id=int(message.text))
    await message.answer("Введите название книги:")
    await state.set_state(AddBook.name)


@router_fsm.message(AddBook.name)
async def add_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer('Введите имя автора:')
    await state.set_state(AddBook.author)

@router_fsm.message(AddBook.author)
async def add_author(message: Message, state: FSMContext):
    await state.update_data(author=message.text)
    await message.answer('Введите жанр книги:')
    await state.set_state(AddBook.genre)

@router_fsm.message(AddBook.genre)
async def add_genre(message: Message, state: FSMContext):
    await state.update_data(genre=message.text)
    data = await state.get_data()

    await message.answer(f"Книга добавлена!\n"f"Номер книги - {data['book_id']}\n"f"Название - {data['name']}\n"f"Автор - {data['author']}\n"f"Жанр - {data['genre']}"
    )
    await db.add_book(
        name=data['name'],
        author=data['author'],
        book_id=data['book_id'],
        genre=data['genre']
    )
    await state.clear()
