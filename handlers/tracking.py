from aiogram import Router
from aiogram.types import Message
from services.storage import get_complaint

router = Router()

@router.message(lambda m: m.text.startswith("/track"))
async def track(message: Message):

    cid = message.text.split(" ")[1]

    complaint = get_complaint(cid)

    if not complaint:
        await message.answer("Complaint not found.")
        return

    await message.answer(
        f"Complaint ID: {complaint['id']}\n"
        f"Category: {complaint['classification']}\n"
        f"Priority: {complaint['priority']}\n"
        f"Status: {complaint['status']}\n\n"
        f"Message: {complaint['message']}"
    )