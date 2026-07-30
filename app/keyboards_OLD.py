from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Jam Operasional"),
            KeyboardButton(text="Alamat"),
        ],
        [
            KeyboardButton(text="Cara Daftar"),
            KeyboardButton(text="Kontak"),
        ],
    ],
    resize_keyboard=True,
    # one_time_keyboard=False,
    # is_persistent=True,
)
