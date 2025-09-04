from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

language = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🇺🇿 O'zbek tili")],
        [KeyboardButton(text="🇷🇺 Русский язык")],
    ],
    resize_keyboard=True
)

mebel_turi = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🛏️ Krovat")],
        [KeyboardButton(text="🚪 Shkaf")],
        [KeyboardButton(text="🪑 Stol")],
        [KeyboardButton(text="🗄️ Komod")],
        [KeyboardButton(text="📚 Polka")],
        [KeyboardButton(text="🎨 Maxsus dizayn")],
    ],
    resize_keyboard=True
)

contact = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='📞 Telefon raqam', request_contact=True)]
    ],
    resize_keyboard=True
)