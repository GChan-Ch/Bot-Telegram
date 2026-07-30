from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_main_menu():
    builder = InlineKeyboardBuilder()

    builder.button(text="🕒 Jam Operasional", callback_data="faq_jam")
    builder.button(text="📍 Alamat", callback_data="faq_alamat")
    builder.button(text="📝 Cara Daftar", callback_data="faq_daftar")
    builder.button(text="☎️ Kontak", callback_data="faq_kontak")

    builder.adjust(2)

    return builder.as_markup()
