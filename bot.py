import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8392185587:AAEBdVUHch7BM7EXsxxl4JCQa6qVZDiVnDE"

bot = Bot(token=TOKEN)
dp = Dispatcher()

scores = {}

@dp.message()
async def start(message: types.Message):
    keyboard = InlineKeyboardMarkup().add(
        InlineKeyboardButton("👆 Клик!", callback_data="click")
    )
    scores[message.from_user.id] = 0
    await message.answer("Добро пожаловать в кликер! Нажимай кнопку 👆", reply_markup=keyboard)

@dp.callback_query()
async def click(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    scores[user_id] += 1
    await callback.message.edit_text(
        f"Твои очки: {scores[user_id]}",
        reply_markup=callback.message.reply_markup
    )

async def main():
    await dp.start_polling(bot)

asyncio.run(main())
