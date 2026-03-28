import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN

from handlers import start
from handlers import registration
from handlers import complaints
from handlers import assistant
from handlers import tracking
from handlers import admin

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

async def main():

    dp.include_router(start.router)
    dp.include_router(registration.router)
    dp.include_router(complaints.router)
    dp.include_router(assistant.router)
    dp.include_router(tracking.router)
    dp.include_router(admin.router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())