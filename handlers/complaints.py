from aiogram import Router
from aiogram.types import Message

from services.storage import get_user, save_complaint
from services.ai_service import classify_complaint, detect_priority

router = Router()

waiting_for_complaint = set()

@router.message(lambda m: m.text == "Make Complaint")
async def start_complaint(message: Message):

    waiting_for_complaint.add(message.from_user.id)

    await message.answer("Please describe your complaint.")


@router.message()
async def receive_complaint(message: Message):

    if message.from_user.id not in waiting_for_complaint:
        return

    user = get_user(message.from_user.id)

    text = message.text

    category = classify_complaint(text)

    priority = detect_priority(text)

    cid = save_complaint(
        user["name"],
        user["username"],
        user["stylus"],
        text,
        category,
        priority
    )

    await message.answer(
        f"Complaint received.\n"
        f"Complaint ID: {cid}\n"
        f"Category: {category}\n"
        f"Priority: {priority}"
    )

    waiting_for_complaint.remove(message.from_user.id)