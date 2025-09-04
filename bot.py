import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from buttons import language, mebel_turi, contact
from config import BOT_TOKEN, ADMIN_CHAT_ID

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

class OrderStates(StatesGroup):
    waiting_for_language = State()
    waiting_for_furniture_type = State()
    waiting_for_size = State()
    waiting_for_additional_info = State()
    waiting_for_contact = State()

async def main():
    logger.info("Starting Furniture Order Bot...")
    
    storage = MemoryStorage()
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=storage)

    async def send_order_to_admin_and_channel(order_data: dict):
        """Buyurtma ma'lumotlarini admin va kanalga jo'natish"""
        order_text = (
            "🛒 YANGI BUYURTMA!\n\n"
            f"👤 Mijoz: {order_data['user_name']}\n"
            f"📞 Tel: {order_data['phone']}\n"
            f"🏷️ Mebel turi: {order_data['furniture_type']}\n"
            f"📏 O'lchamlar: {order_data['size']}\n"
            f"💡 Qo'shimcha: {order_data.get('additional_info', 'Yo\'q')}\n"
            f"🆚 User ID: {order_data['user_id']}\n"
            f"👤 Username: @{order_data.get('username', 'Yo\'q')}"
        )
        
        try:
            # Adminga jo'natish
            await bot.send_message(ADMIN_CHAT_ID, order_text)
            logger.info(f"Buyurtma adminga jo'natildi: {order_data['user_id']}")
        except Exception as e:
            logger.error(f"Adminga jo'natishda xato: {e}")
        
        # try:
        #     # Kanalga jo'natish
        #     await bot.send_message(CHANNEL_ID, order_text)
        #     logger.info(f"Buyurtma kanalga jo'natildi: {order_data['user_id']}")
        # except Exception as e:
        #     logger.error(f"Kanalga jo'natishda xato: {e}")

    @dp.message(Command("start"))
    async def cmd_start(message: types.Message, state: FSMContext):
        await message.answer(
            "Assalomu alaykum, xurmatli mijoz. Tilni tanlang:\n"
            "Здравствуйте, уважаемый клиент. Выберите язык:",
            reply_markup=language
        )
        await state.set_state(OrderStates.waiting_for_language)

    @dp.message(OrderStates.waiting_for_language, F.text == "🇺🇿 O'zbek tili")
    async def handle_uzbek(message: types.Message, state: FSMContext):
        await message.answer("Qaysi turdagi mebelni xohlaysiz?", reply_markup=mebel_turi)
        await state.set_state(OrderStates.waiting_for_furniture_type)

    @dp.message(OrderStates.waiting_for_language, F.text == "🇷🇺 Русский язык")
    async def handle_russian(message: types.Message, state: FSMContext):
        await message.answer("Выберите тип мебели:", reply_markup=mebel_turi)
        await state.set_state(OrderStates.waiting_for_furniture_type)

    @dp.message(OrderStates.waiting_for_furniture_type)
    async def handle_furniture_type(message: types.Message, state: FSMContext):
        await state.update_data(furniture_type=message.text)
        await message.answer(
            "Ajoyib tanlov! Endi bizga kerakli o'lchamlarni yozib yuboring:\n"
            "Masalan: 150x60x40 yoki 150 sm uzunlik, 60 sm kenglik, 40 sm balandlik"
        )
        await state.set_state(OrderStates.waiting_for_size)

    @dp.message(OrderStates.waiting_for_size)
    async def handle_size(message: types.Message, state: FSMContext):
        await state.update_data(size=message.text)
        await message.answer("Yana biror qo'shimcha istagingiz bormi? (material, rang, dizayn...)")
        await state.set_state(OrderStates.waiting_for_additional_info)

    @dp.message(OrderStates.waiting_for_additional_info)
    async def handle_additional_info(message: types.Message, state: FSMContext):
        await state.update_data(additional_info=message.text)
        await message.answer(
            "Buyurtmangizni tayyorlash uchun iltimos, bog'lanish uchun raqamingizni yozing yoki 'Telefon raqam' tugmasini bosing:",
            reply_markup=contact
        )
        await state.set_state(OrderStates.waiting_for_contact)

    @dp.message(OrderStates.waiting_for_contact, F.contact)
    async def handle_contact(message: types.Message, state: FSMContext):
        phone = message.contact.phone_number
        user_data = await state.get_data()
        
        order_data = {
            'user_id': message.from_user.id,
            'user_name': f"{message.from_user.first_name} {message.from_user.last_name or ''}".strip(),
            'username': message.from_user.username,
            'phone': phone,
            'furniture_type': user_data.get('furniture_type', 'Noma\'lum'),
            'size': user_data.get('size', 'Noma\'lum'),
            'additional_info': user_data.get('additional_info', 'Yo\'q')
        }
        
        # Admin va kanalga jo'natish
        await send_order_to_admin_and_channel(order_data)
        
        await message.answer(
            "✅ Rahmat! Sizning buyurtmangiz qabul qilindi!\n"
            "🎁 Bugun buyurtma qoldirganlar uchun maxsus 10% chegirma!\n"
            "📞 Bizning dizaynerimiz tez orada siz bilan bog'lanadi.\n\n"
            "Yana buyurtma berish uchun /start ni bosing.",
            reply_markup=types.ReplyKeyboardRemove()
        )
        await state.clear()

    @dp.message(OrderStates.waiting_for_contact)
    async def handle_phone_text(message: types.Message, state: FSMContext):
        phone = message.text
        user_data = await state.get_data()
        
        order_data = {
            'user_id': message.from_user.id,
            'user_name': f"{message.from_user.first_name} {message.from_user.last_name or ''}".strip(),
            'username': message.from_user.username,
            'phone': phone,
            'furniture_type': user_data.get('furniture_type', 'Noma\'lum'),
            'size': user_data.get('size', 'Noma\'lum'),
            'additional_info': user_data.get('additional_info', 'Yo\'q')
        }
        
        # Admin va kanalga jo'natish
        await send_order_to_admin_and_channel(order_data)
        
        await message.answer(
            "✅ Rahmat! Sizning buyurtmangiz qabul qilindi!\n"
            "🎁 Bugun buyurtma qoldirganlar uchun maxsus 10% chegirma!\n"
            "📞 Bizning dizaynerimiz tez orada siz bilan bog'lanadi.\n\n"
            "Yana buyurtma berish uchun /start ni bosing.",
            reply_markup=types.ReplyKeyboardRemove()
        )
        await state.clear()

    @dp.message(Command("admin"))
    async def admin_stats(message: types.Message):
        """Admin uchun statistikalar"""
        if str(message.from_user.id) == ADMIN_CHAT_ID:
            await message.answer("👋 Admin paneliga xush kelibsiz!")
        else:
            await message.answer("Sizga ruxsat yo'q!")

    try:
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"Error starting bot: {e}")
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())