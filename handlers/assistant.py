from aiogram import Router
from aiogram.types import Message
from services.ai_service import ask_ai

router = Router()

@router.message(lambda m: m.text == "Talk to Assistant")
async def start_ai(message: Message):

    await message.answer("Ask me anything.")


@router.message()
async def ai_chat(message: Message):

    response = ask_ai(message.text)

    await message.answer(response)