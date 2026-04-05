from aiogram import Router
from aiogram.types import Message

from src.services.spread_calculator import calculate_spread

router = Router()

@router.message()
async def handle_spread(message: Message):
    try:
        data = message.text.split()

        if len(data) != 3:
            raise ValueError()

        result = calculate_spread(
            data[0],
            data[1],
            data[2],
        )

        await message.answer(
            f"Profit: {result['profit']}\n"
            f"Spread: {result['spread_percent']}%"
        )

    except ValueError:
        await message.answer(
            "Send data in format:\n"
            "price1 price2 amount\n"
            "Example: 12.5 13,2 100\n"
        )
