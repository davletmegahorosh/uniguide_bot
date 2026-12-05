from aiogram import Router, F
from aiogram.enums import ChatAction
from aiogram.types import Message
from database.db import increment_request_count
from services.llm_service import get_ai_response
from keyboards.inline import get_rating_keyboard

router = Router()


@router.message(F.text & ~F.text.startswith("/"))
async def handle_user_question(message: Message):
    await message.bot.send_chat_action(chat_id=message.chat.id, action=ChatAction.TYPING)

    ai_answer = await get_ai_response(message.text)

    total_requests = await increment_request_count(
        user_id=message.from_user.id,
        username=message.from_user.username,
    )

    await message.answer(ai_answer)

    if total_requests > 0 and total_requests % 20 == 0:
        await message.answer(
            f"🎉 You have reached <b>{total_requests}</b> queries!\n"
            "Please rate the quality and service of UniGuide AI:",
            reply_markup=get_rating_keyboard(),
            parse_mode="HTML",
        )

