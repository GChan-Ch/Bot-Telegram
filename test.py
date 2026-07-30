import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO)

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    print("Command /start diterima")
    await message.answer("Halo! Saya siap membantu.")


@dp.message()
async def echo(message: Message):
    print("Pesan:", message.text)
    await message.answer(f"Anda berkata: {message.text}")


async def main():
    print("Bot sedang berjalan...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
