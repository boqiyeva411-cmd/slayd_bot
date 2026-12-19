from aiogram import Router, F
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from aiogram.filters import Command

from services.subscription import (
    check_subscription,
    get_subscription_keyboard,
)
from database.db import get_user_language

router = Router()


MENU_TEXT = {
    "uz": "Asosiy menyu:",
    "en": "Main menu:",
    "ru": "Главное меню:",
}


BUTTONS = {
    "uz": [
        ("🤖 AI taqdimot yaratish", "create_presentation"),
        ("🌐 Tilni o'zgartirish", "change_language"),
        ("ℹ️ Yordam", "help"),
    ],
    "en": [
        ("🤖 Create AI presentation", "create_presentation"),
        ("🌐 Change language", "change_language"),
        ("ℹ️ Help", "help"),
    ],
    "ru": [
        ("🤖 Создать AI презентацию", "create_presentation"),
        ("🌐 Изменить язык", "change_language"),
        ("ℹ️ Помощь", "help"),
    ],
}


# ============================================================
# ASOSIY MENYU KLAVIATURASI
# ============================================================

def main_menu_keyboard(lang: str) -> InlineKeyboardMarkup:
    buttons = [
        [
            InlineKeyboardButton(
                text=text,
                callback_data=callback_data,
            )
        ]
        for text, callback_data in BUTTONS.get(
            lang,
            BUTTONS["uz"],
        )
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


# ============================================================
# YORDAM OYNASI KLAVIATURASI
# ============================================================

def help_keyboard(lang: str) -> InlineKeyboardMarkup:
    if lang == "en":
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="🤖 Create AI presentation",
                        callback_data="create_presentation",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="🏠 Main menu",
                        callback_data="back_to_main_menu",
                    )
                ],
            ]
        )

    if lang == "ru":
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="🤖 Создать AI-презентацию",
                        callback_data="create_presentation",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="🏠 Главное меню",
                        callback_data="back_to_main_menu",
                    )
                ],
            ]
        )

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🤖 AI taqdimot yaratish",
                    callback_data="create_presentation",
                )
            ],
            [
                InlineKeyboardButton(
                    text="🏠 Asosiy menyu",
                    callback_data="back_to_main_menu",
                )
            ],
        ]
    )


# ============================================================
# ASOSIY MENYUNI KO'RSATISH
# ============================================================

async def show_main_menu(
    message: Message,
    lang: str,
) -> None:
    await message.answer(
        MENU_TEXT.get(
            lang,
            MENU_TEXT["uz"],
        ),
        reply_markup=main_menu_keyboard(lang),
    )


# ============================================================
# /MENU VA MATNLI "MENYU" TUGMALARI
# ============================================================

@router.message(Command("menu"))
@router.message(F.text.in_({"Asosiy menyu", "Main menu", "Главное меню"}))
async def cmd_menu(message: Message) -> None:
    is_subscribed = await check_subscription(
        message.bot,
        message.from_user.id,
    )

    if not is_subscribed:
        await message.answer(
            "🔒 Botdan foydalanish uchun quyidagi majburiy kanallarga obuna bo'ling:",
            reply_markup=await get_subscription_keyboard(),
        )
        return

    lang = await get_user_language(message.from_user.id)
    await show_main_menu(message, lang)


# ============================================================
# TILNI O'ZGARTIRISH
# ============================================================

@router.callback_query(F.data == "change_language")
async def change_language(callback: CallbackQuery) -> None:
    is_subscribed = await check_subscription(
        callback.bot,
        callback.from_user.id,
    )

    if not is_subscribed:
        await callback.answer(
            "🔒 Botdan foydalanish uchun barcha majburiy kanallarga obuna bo'lishingiz kerak!",
            show_alert=True,
        )
        await callback.message.answer(
            "🔒 Botdan foydalanish uchun quyidagi majburiy kanallarga obuna bo'ling:",
            reply_markup=await get_subscription_keyboard(),
        )
        return

    from handlers.start import language_keyboard

    await callback.message.edit_text(
        "Tilni tanlang / Choose language / Выберите язык:",
        reply_markup=language_keyboard(),
    )
    await callback.answer()


# ============================================================
# YORDAM (/help VA TUGMA)
# ============================================================

HELP_TEXT = {
    "uz": (
        "ℹ️ <b>Yordam</b>\n\n"
        "🤖 <b>AI taqdimot yaratish</b>\n"
        "Sun'iy intellekt yordamida professional PowerPoint taqdimot yarating.\n\n"
        "📌 <b>Qanday ishlaydi?</b>\n\n"
        "1️⃣ <b>AI taqdimot yaratish</b> tugmasini bosing.\n"
        "2️⃣ Taqdimot mavzusini yozing.\n"
        "3️⃣ 5 dan 20 gacha slayd sonini tanlang.\n"
        "4️⃣ Fan yoki sohani tanlang.\n"
        "5️⃣ Dizayn uslubini tanlang.\n"
        "6️⃣ AI taqdimotni tayyorlaydi.\n\n"
        "📊 Tayyor taqdimot <b>PPTX</b> formatida yuboriladi.\n\n"
        "🔄 Taqdimot tayyor bo'lgach, <b>Yana taqdimot yaratish</b> tugmasi orqali yangi taqdimot yaratishingiz mumkin."
    ),
    "en": (
        "ℹ️ <b>Help</b>\n\n"
        "🤖 <b>Create AI presentation</b>\n"
        "Create a professional PowerPoint presentation using artificial intelligence.\n\n"
        "📌 <b>How does it work?</b>\n\n"
        "1️⃣ Press <b>Create AI presentation</b>.\n"
        "2️⃣ Enter your presentation topic.\n"
        "3️⃣ Choose 5 to 20 slides.\n"
        "4️⃣ Select a subject or field.\n"
        "5️⃣ Choose a design style.\n"
        "6️⃣ AI will generate the presentation.\n\n"
        "📊 The finished presentation will be sent in <b>PPTX</b> format.\n\n"
        "🔄 After the presentation is ready, use <b>Create another presentation</b> to make a new one."
    ),
    "ru": (
        "ℹ️ <b>Помощь</b>\n\n"
        "🤖 <b>Создать AI-презентацию</b>\n"
        "Создайте профессиональную презентацию PowerPoint с помощью искусственного интеллекта.\n\n"
        "📌 <b>Как это работает?</b>\n\n"
        "1️⃣ Нажмите <b>Создать AI-презентацию</b>.\n"
        "2️⃣ Напишите тему презентации.\n"
        "3️⃣ Выберите от 5 до 20 слайдов.\n"
        "4️⃣ Выберите предмет или сферу.\n"
        "5️⃣ Выберите дизайн.\n"
        "6️⃣ AI подготовит презентацию.\n\n"
        "📊 Готовая презентация будет отправлена в формате <b>PPTX</b>.\n\n"
        "🔄 После создания используйте кнопку <b>Создать ещё презентацию</b>, чтобы создать новую."
    ),
}


@router.message(Command("help"))
@router.message(F.text.in_({"ℹ️ Yordam", "ℹ️ Help", "ℹ️ Помощь", "Yordam", "Help", "Помощь"}))
async def cmd_help(message: Message) -> None:
    """/help buyrug'i va tekstli tugmalar uchun handler."""
    is_subscribed = await check_subscription(message.bot, message.from_user.id)
    if not is_subscribed:
        await message.answer(
            "🔒 Botdan foydalanish uchun quyidagi majburiy kanallarga obuna bo'ling:",
            reply_markup=await get_subscription_keyboard(),
        )
        return

    lang = await get_user_language(message.from_user.id)
    await message.answer(
        HELP_TEXT.get(lang, HELP_TEXT["uz"]),
        reply_markup=help_keyboard(lang),
        parse_mode="HTML",
    )


@router.callback_query(F.data == "help")
async def show_help(callback: CallbackQuery) -> None:
    """Inline 'Yordam' tugmasi uchun handler."""
    is_subscribed = await check_subscription(callback.bot, callback.from_user.id)
    if not is_subscribed:
        await callback.answer("🔒 Avval barcha majburiy kanallarga obuna bo'ling!", show_alert=True)
        await callback.message.answer(
            "🔒 Botdan foydalanish uchun quyidagi majburiy kanallarga obuna bo'ling:",
            reply_markup=await get_subscription_keyboard(),
        )
        return

    lang = await get_user_language(callback.from_user.id)
    await callback.message.answer(
        HELP_TEXT.get(lang, HELP_TEXT["uz"]),
        reply_markup=help_keyboard(lang),
        parse_mode="HTML",
    )
    await callback.answer()


# ============================================================
# YORDAMDAN ASOSIY MENYUGA QAYTISH
# ============================================================

@router.callback_query(F.data == "back_to_main_menu")
async def back_to_main_menu(callback: CallbackQuery) -> None:
    is_subscribed = await check_subscription(callback.bot, callback.from_user.id)
    if not is_subscribed:
        await callback.answer("🔒 Avval barcha majburiy kanallarga obuna bo'ling!", show_alert=True)
        await callback.message.answer(
            "🔒 Botdan foydalanish uchun quyidagi majburiy kanallarga obuna bo'ling:",
            reply_markup=await get_subscription_keyboard(),
        )
        return

    lang = await get_user_language(callback.from_user.id)
    await callback.message.answer(
        MENU_TEXT.get(lang, MENU_TEXT["uz"]),
        reply_markup=main_menu_keyboard(lang),
    )
    await callback.answer()