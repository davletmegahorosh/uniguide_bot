from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from database.db import register_user
from keyboards.inline import get_start_keyboard

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await register_user(message.from_user.id, message.from_user.username)
    text = (
        f"Hello, <b>{message.from_user.first_name}</b>! 👋\n\n"
        "I am <b>UniGuide AI</b>, your virtual university assistant.\n"
        "Just type your question below, and I will help you with class schedules, enrollment "
        "certificates, campus Wi-Fi, library access, dormitories, or direct you to the right "
        "Study Department office.\n\n"
        "If you'd like to share feedback or report an issue, click the button below or use /feedback."
    )
    await message.answer(text, reply_markup=get_start_keyboard(), parse_mode="HTML")


@router.message(Command("help"))
async def cmd_help(message: Message):
    text = (
        "ℹ️ <b>How to use UniGuide AI:</b>\n"
        "• Simply send any question about university logistics or student life.\n"
        "• /feedback — send feedback or a suggestion to the administrator.\n"
        "• /start — restart the bot."
    )
    await message.answer(text, parse_mode="HTML")

