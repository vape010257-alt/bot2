import asyncio
import os
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import FSInputFile, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.filters import Command

TOKEN = '8732194639:AAFjIAfP40zZgb4-3NYrodmV1dxmPP_s4uk'

async def main():
    # Если ты используешь VPN (v2rayTun со скрина), 
    # убедись, что он включен в режиме "Global" (Общий режим).
    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    @dp.message(Command("start"))
    async def cmd_start(message: types.Message):
        await message.answer("Бот запущен! Если видишь это сообщение — мы победили сеть.")

    print(">>> ПРОБУЕМ ЗАПУСТИТЬ НАПРЯМУЮ...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())