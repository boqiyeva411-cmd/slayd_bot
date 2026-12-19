from aiogram import Bot
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.exceptions import TelegramBadRequest, TelegramForbiddenError

from config import config
from database.db import get_required_channels


ALLOWED_STATUSES = {
    "member",
    "administrator",
    "creator",
}


async def get_channels() -> list[str]:
    """
    Majburiy kanallarni bazadan oladi.
    Agar baza bo'sh bo'lsa, config.py / .env dagi
    REQUIRED_CHANNELS qiymatidan foydalanadi.
    """

    channels = await get_required_channels()

    if channels:
        return channels

    return config.required_channels


async def check_subscription(
    bot: Bot,
    user_id: int,
) -> bool:
    """
    Foydalanuvchining barcha majburiy kanallarga
    a'zo ekanligini tekshiradi.
    """

    channels = await get_channels()

    # Majburiy kanallar umuman belgilanmagan bo'lsa,
    # foydalanuvchini o'tkazmaymiz.
    if not channels:
        return False

    for channel in channels:
        try:
            member = await bot.get_chat_member(
                chat_id=channel,
                user_id=user_id,
            )

            if member.status not in ALLOWED_STATUSES:
                return False

        except (
            TelegramBadRequest,
            TelegramForbiddenError,
        ):
            return False

    return True


async def get_subscription_keyboard() -> InlineKeyboardMarkup:
    """
    Majburiy kanallarga obuna bo'lish tugmalarini
    va "Tekshirish" tugmasini yaratadi.
    """

    channels = await get_channels()

    buttons = []

    for channel in channels:
        clean_channel = channel.strip()

        if not clean_channel:
            continue

        username = clean_channel.lstrip("@")

        buttons.append(
            [
                InlineKeyboardButton(
                    text=f"📢 {clean_channel}",
                    url=f"https://t.me/{username}",
                )
            ]
        )

    buttons.append(
        [
            InlineKeyboardButton(
                text="✅ Tekshirish",
                callback_data="check_subscription",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=buttons
    )