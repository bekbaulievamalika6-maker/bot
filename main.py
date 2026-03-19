import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

# dotenv
import os
from dotenv import load_dotenv
load_dotenv()

BOT_TOKEN = os.getenv("TOKEN")
bot = Bot(token=BOT_TOKEN)
dp=Dispatcher()

@dp.message(CommandStart())
async def hello(message: Message):
    await message.answer(f"Hello {message.from_user.first_name}!")

@dp.message(Command('help'))
async def help(message: Message):
    await message.answer(f"qanday jardem kerek?")

@dp.message(Command('about'))
async def about(message: Message):
    await message.answer(f"about me?")

async def main():
    print("isledi")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())