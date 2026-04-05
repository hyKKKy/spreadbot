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

        buy_price = float(data[0])
        sell_price = float(data[1])
        amount = float(data[2])

        result = calculate_spread(
            buy_price,
            sell_price,
            amount,
        )

        await message.answer(
            f"Profit: {result['profit']}\n"
            f"Spread: {result['spread_percent']}%"
        )

    except ValueError:
        await message.answer(
            "Send data in format:\n"
            "price1 price2 amount\n"
        )
