from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.filters import Command
from aiogram.types import Message
from faq_service import search
from faq_service import get_all_questions
from database import log_chat
# from app.keyboards_OLD import menu_keyboard
from keyboards import get_main_menu
from aiogram.types import CallbackQuery

import faq_service

print("FAQ SERVICE:", faq_service.__file__)


router = Router()


@router.callback_query()
async def callback_handler(callback: CallbackQuery):

    mapping = {
        "faq_jam": "jam operasional",
        "faq_alamat": "alamat",
        "faq_daftar": "cara daftar",
        "faq_kontak": "kontak",
    }

    question = mapping.get(callback.data)

    if question:
        answer = search(question)
        await callback.message.answer(answer)

    await callback.answer()


@router.message(CommandStart())
async def start(message: Message):

    await message.answer(
        "Halo 👋\n\n"
        "Silakan pilih menu di bawah.",
        reply_markup=get_main_menu()
    )

# @router.message(CommandStart())
# async def start(message: Message):

#     await message.reply(
#         "Halo 👋\n\n"
#         "Selamat datang di FAQ Bot.\n"
#         "Silakan pilih menu atau ketik pertanyaan.",
#         reply_markup=menu_keyboard
#     )


@router.message(Command("help"))
async def help_command(message: Message):

    await message.answer(
        """
📖 Bantuan

/start - Mulai Bot
/help - Bantuan
/faq - Daftar FAQ

Anda juga dapat langsung mengetik pertanyaan.
"""
    )


@router.message(Command("faq"))
async def faq_command(message: Message):

    questions = get_all_questions()

    text = "📌 Daftar FAQ\n\n"

    for q in questions:

        text += f"• {q}\n"

    await message.answer(text)


@router.message()
async def faq(message: Message):

    question = message.text.lower()

    answer = search(question)

    if answer is None:

        answer = "Maaf, saya hanya bisa menjawab pertanyaan yang ada di list FAQ. ketik /faq untuk melihat daftar pertanyaan atau ketik /help untuk bantuan."

    log_chat(
        str(message.from_user.id),
        message.from_user.username,
        message.from_user.full_name,
        question,
        answer
    )

    await message.answer(answer)
