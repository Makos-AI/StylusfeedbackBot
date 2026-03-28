from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Make Complaint")],
        [KeyboardButton(text="Make Suggestion")],
        [KeyboardButton(text="Lodge Error")],
        [KeyboardButton(text="Talk to Assistant")]
    ],
    resize_keyboard=True
)

classification_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="UX"), KeyboardButton(text="Backend")],
        [KeyboardButton(text="Performance"), KeyboardButton(text="Payment")],
        [KeyboardButton(text="Other")]
    ],
    resize_keyboard=True
)