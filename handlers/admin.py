from aiogram import Router
from aiogram.filters import Command 
from aiogram.types import Message
from config import ADMIN_IDS

from services.storage import update_status
from services.analytics import complaint_stats

router = Router()
@router.message()
async def get_id(message: Message):
    await message.answer(f"Your Telegram ID is: {message.from_user.id}")

@router.message(lambda m: m.text.startswith("/resolve"))
async def resolve(message: Message):

    if message.from_user.id not in ADMIN_IDS:
        return

    cid = message.text.split(" ")[1]

    update_status(cid, "RESOLVED")

    await message.answer(f"{cid} marked as RESOLVED")


@router.message(Command("analytics"))
async def analytics(message: Message):

    if message.from_user.id not in ADMIN_IDS:
        return

    cats, pri = complaint_stats()

    await message.answer(
        f"Top Categories:\n{cats}\n\n"
        f"Priority Distribution:\n{pri}"
    )