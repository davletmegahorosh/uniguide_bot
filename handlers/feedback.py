from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, CallbackQuery
from config.settings import ADMIN_ID
from database.db import add_rating
from keyboards.inline import get_cancel_feedback_keyboard

router = Router()


class FeedbackState(StatesGroup):
    waiting_for_text = State()


@router.message(Command("feedback"))
async def cmd_feedback(message: Message, state: FSMContext):
    await state.set_state(FeedbackState.waiting_for_text)
    await message.answer(
        "📝 Please type your feedback, question, or suggestion in a single message:",
        reply_markup=get_cancel_feedback_keyboard(),
    )


@router.callback_query(F.data == "leave_feedback")
async def cb_leave_feedback(callback: CallbackQuery, state: FSMContext):
    await state.set_state(FeedbackState.waiting_for_text)
    await callback.message.answer(
        "📝 Please type your feedback, question, or suggestion in a single message:",
        reply_markup=get_cancel_feedback_keyboard(),
    )
    await callback.answer()


@router.callback_query(F.data == "cancel_feedback")
async def cb_cancel_feedback(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.edit_text("❌ Feedback submission canceled.")
    await callback.answer()


@router.message(FeedbackState.waiting_for_text)
async def process_feedback_text(message: Message, state: FSMContext, bot: Bot):
    user = message.from_user
    username_str = f"@{user.username}" if user.username else "no username"

    admin_text = (
        "📩 <b>New Feedback for UniGuide AI!</b>\n\n"
        f"👤 <b>From:</b> {user.full_name} ({username_str})\n"
        f"🆔 <b>User ID:</b> <code>{user.id}</code>\n\n"
        f"💬 <b>Message:</b>\n{message.text}"
    )

    try:
        await bot.send_message(chat_id=ADMIN_ID, text=admin_text, parse_mode="HTML")
        await message.answer("✅ Thank you! Your feedback has been sent to the administrator.")
    except Exception:
        await message.answer("⚠️ Failed to deliver feedback to the administrator. Please try again later.")

    await state.clear()


@router.callback_query(F.data.startswith("rate_"))
async def process_rating(callback: CallbackQuery):
    rating_value = int(callback.data.split("_")[1])
    user_id = callback.from_user.id

    await add_rating(user_id=user_id, rating=rating_value)

    await callback.message.edit_text(
        f"🙏 Thank you for rating us <b>{rating_value}/5</b>!\n"
        "Your rating helps us improve UniGuide AI.",
        parse_mode="HTML",
    )
    await callback.answer("Rating saved!")

