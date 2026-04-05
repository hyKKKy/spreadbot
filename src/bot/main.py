import asyncio
import sys
from pathlib import Path

from aiogram import Bot
from aiogram import Dispatcher

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.bot.handlers.spread_handler import router
from src.config.settings import BOT_TOKEN
from src.utils.logger import setup_logger


async def main():
    logger = setup_logger()

    bot = Bot(token=BOT_TOKEN)

    dp = Dispatcher()

    dp.include_router(router)

    logger.info("Bot started")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
