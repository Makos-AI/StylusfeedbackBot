from aiogram import Router
from aiogram.types import Message
from services.storage import save_user, get_user
from keyboards.menus import main_menu

router = Router()

@router.message()
async def register_user(message: Message):

    existing = get_user(message.from_user.id)

    if existing:
        return

    stylus_username = message.text

    save_user(
        message.from_user.full_name,
        message.from_user.username,
        message.from_user.id,
        stylus_username
    )

    await message.answer(
        "Registration successful.\n\nChoose an option:",
        reply_markup=main_menu
    )