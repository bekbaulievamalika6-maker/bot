import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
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

async def main():
    print("isledi")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())