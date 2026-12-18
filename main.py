import asyncio
import logging
from handlers import commands, echo, fsm_books
from database import db
from config import dp, bot
from aiogram.types import BotCommand


async def set_commands():
    commands = [
        BotCommand(command='start', description='Старт бота'),
        BotCommand(command='add_book', description='Добавить книгу'),
        BotCommand(command='books', description='Показать книги')
    ]
    await bot.set_my_commands(commands)

async def on_startup():
    await db.init_db()
    await set_commands()
    await bot.send_message(chat_id=653405287, text="Бот запущен")


dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_books.router_fsm)
dp.include_router(router=echo.router_echo)


dp.startup.register(on_startup)




if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))
