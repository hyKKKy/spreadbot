from aiogram.types import ReplyKeyboardMarkup
from aiogram.types import KeyboardButton


def get_main_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Calculate spread")]
        ],
        resize_keyboard=True,
    )

    return keyboard
