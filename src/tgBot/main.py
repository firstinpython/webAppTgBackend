import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

#TODO добавить ключи в .env файл
BOT_TOKEN = "6953197328:AAHvzfpU1PbALEdo4mcRtmFeAzH8csOn-UI"
WEBAPP_URL = " http://127.0.0.1:8000"  # например: https://your-domain.com

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: types.Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Открыть магазин",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ]
    ])
    await message.answer(
        "Привет! Жми кнопку — откроется WebApp внутри Telegram 👇",
        reply_markup=kb
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main(), debug=True)
