from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from services.storage import get_user
from keyboards.menus import main_menu

router = Router()

@router.message(Command("start"))
async def start(message: Message):

    user = get_user(message.from_user.id)

    if user:

        await message.answer(
            f"Welcome back {user['stylus']}!\n\n"
            "Select an option:",
            reply_markup=main_menu
        )

    else:

        await message.answer(
            "Welcome to Stylus Support Bot.\n\n"
            "Please enter your Stylus username to register."
        )