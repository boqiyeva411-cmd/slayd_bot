from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from aiogram.exceptions import TelegramBadRequest

from services.subscription import (
    check_subscription,
    get_subscription_keyboard,
)
from database.db import get_or_create_user, set_user_language

router = Router()


def language_keyboard() -> InlineKeyboardMarkup:
    """Tilni tanlash uchun klaviatura."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🇺🇿 O'zbekcha",
                    callback_data="lang_uz",
                )
            ],
            [
                InlineKeyboardButton(
                    text="🇬🇧 English",
                    callback_data="lang_en",
                )
            ],
            [
                InlineKeyboardButton(
                    text="🇷🇺 Русский",
                    callback_data="lang_ru",
                )
            ],
        ]
    )


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    # Foydalanuvchini bazaga qo'shamiz yoki mavjud bo'lsa yangilaymiz
    await get_or_create_user(
        message.from_user.id,
        message.from_user.username,
    )

    # Obunani tekshirish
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

    # Barcha majburiy kanallarga obuna bo'lingan
    await message.answer(
        "Tilni tanlang / Choose language / Выберите язык:",
        reply_markup=language_keyboard(),
    )


@router.callback_query(F.data == "check_subscription")
async def check_subscription_callback(callback: CallbackQuery) -> None:
    is_subscribed = await check_subscription(
        callback.bot,
        callback.from_user.id,
    )

    if not is_subscribed:
        await callback.answer(
            "❌ Hali barcha kanallarga obuna bo'lmadingiz!",
            show_alert=True,
        )
        return

    # Obuna tasdiqlandi — tugmani til tanlash menyusiga almashtiramiz
    try:
        await callback.message.edit_text(
            "✅ Obuna tasdiqlandi!\n\n"
            "Tilni tanlang / Choose language / Выберите язык:",
            reply_markup=language_keyboard(),
        )
    except TelegramBadRequest:
        await callback.message.answer(
            "✅ Obuna tasdiqlandi!\n\n"
            "Tilni tanlang / Choose language / Выберите язык:",
            reply_markup=language_keyboard(),
        )

    await callback.answer()


@router.callback_query(F.data.startswith("lang_"))
async def set_language(callback: CallbackQuery) -> None:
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

    lang_code = callback.data.split("_")[1]

    await set_user_language(
        callback.from_user.id,
        lang_code,
    )

    # Eski til tanlash xabarini o'chiramiz yoki tahrirlaymiz
    try:
        await callback.message.delete()
    except TelegramBadRequest:
        pass

    # Asosiy menyuni chiqaramiz
    from handlers.menu import show_main_menu

    await show_main_menu(
        callback.message,
        lang_code,
    )

    await callback.answer()