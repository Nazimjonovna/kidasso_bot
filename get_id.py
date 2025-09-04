import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# O'zingizning bot tokeningizni qo'ying
BOT_TOKEN = "7916797317:AAGr6pdkr17h0V59TVfD35b38JArK6VTzV0"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    @dp.message(Command("start"))
    async def cmd_start(message: types.Message):
        user_info = (
            f"👤 Sizning ma'lumotlaringiz:\n"
            f"🆔 ID: {message.from_user.id}\n"
            f"📛 Ism: {message.from_user.first_name}\n"
            f"👤 Familiya: {message.from_user.last_name or 'Yoʻq'}\n"
            f"🔗 Username: @{message.from_user.username or 'Yoʻq'}\n"
            f"💬 Chat ID: {message.chat.id}\n\n"
            f"📋 Ushbu ID ni .env faylida ADMIN_CHAT_ID ga qo'ying:\n"
            f"ADMIN_CHAT_ID={message.from_user.id}"
        )
        await message.answer(user_info)

    @dp.message(Command("id"))
    async def cmd_id(message: types.Message):
        chat_info = (
            f"💬 Chat turi: {message.chat.type}\n"
            f"🆔 Chat ID: {message.chat.id}\n"
            f"📛 Sarlavha: {message.chat.title or 'Shaxsiy chat'}\n"
            f"👤 Foydalanuvchi ID: {message.from_user.id}\n"
            f"📛 Foydalanuvchi ismi: {message.from_user.first_name}"
        )
        await message.answer(chat_info)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())