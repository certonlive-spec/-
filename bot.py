import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import WebAppInfo

TOKEN = "8286052524:AAHk1MAyQaLP3Vtp9pv-gi1Uqx0Vo32g96Q"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    # Кнопка открытия Mini App
    markup = types.ReplyKeyboardMarkup(
        keyboard=[
            [types.KeyboardButton(text="Начать знакомства 🚀", web_app=WebAppInfo(url="ССЫЛКА_НА_САЙТ"))]
        ],
        resize_keyboard=True
    )
    await message.answer("Добро пожаловать в Дайвинчик 2.0!", reply_markup=markup)

async def main():
    await dp.start_polling(bot)

if name == "main":
    asyncio.run(main())