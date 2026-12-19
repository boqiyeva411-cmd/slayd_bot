import asyncio
import logging
from contextlib import suppress

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.exceptions import TelegramBadRequest

from config import config
from database.db import (
    get_user_count,
    get_all_user_ids,
    get_required_channels,
    add_required_channel,
    remove_required_channel,
    get_slides_count,
)

router = Router()
logger = logging.getLogger(__name__)


class AdminStates(StatesGroup):
    waiting_broadcast_text = State()
    waiting_new_channel = State()
    waiting_channel_to_remove = State()


def is_admin(user_id: int) -> bool:
    return user_id in config.admin_ids


def admin_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📊 Statistika", callback_data="admin_stats")],
            [InlineKeyboardButton(text="📢 Reklama yuborish", callback_data="admin_broadcast")],
            [InlineKeyboardButton(text="📡 Kanallarni boshqarish", callback_data="admin_channels")],
        ]
    )


def channels_menu_keyboard(channels: list[str]) -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(text=f"❌ {ch}", callback_data=f"remove_channel_{ch}")]
        for ch in channels
    ]
    buttons.append([InlineKeyboardButton(text="➕ Kanal qo'shish", callback_data="add_channel")])
    buttons.append([InlineKeyboardButton(text="⬅️ Orqaga", callback_data="admin_back")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


@router.message(Command("admin"))
async def cmd_admin(message: Message) -> None:
    if not is_admin(message.from_user.id):
        return
    await message.answer("🛠 Admin panel:", reply_markup=admin_menu_keyboard())


@router.callback_query(F.data == "admin_back")
async def admin_back(callback: CallbackQuery) -> None:
    if not is_admin(callback.from_user.id):
        return
    with suppress(TelegramBadRequest):
        await callback.message.edit_text("🛠 Admin panel:", reply_markup=admin_menu_keyboard())
    await callback.answer()


# ---------- Statistika ----------

@router.callback_query(F.data == "admin_stats")
async def show_stats(callback: CallbackQuery) -> None:
    if not is_admin(callback.from_user.id):
        return

    total_users = await get_user_count()
    total_slides = await get_slides_count()

    stats_text = (
        "📊 **Statistika:**\n\n"
        f"👥 **Jami foydalanuvchilar:** {total_users} ta\n"
        f"🖼 **Jami yaratilgan taqdimotlar:** {total_slides} ta"
    )

    # Message is not modified xatosini ushlab qolamiz
    with suppress(TelegramBadRequest):
        await callback.message.edit_text(
            stats_text,
            reply_markup=admin_menu_keyboard(),
            parse_mode="Markdown"
        )
    await callback.answer()


# ---------- Reklama yuborish (broadcast) ----------

@router.callback_query(F.data == "admin_broadcast")
async def ask_broadcast_text(callback: CallbackQuery, state: FSMContext) -> None:
    if not is_admin(callback.from_user.id):
        return
    await callback.message.answer("Yubormoqchi bo'lgan xabar yoki rasmingizni yuboring:")
    await state.set_state(AdminStates.waiting_broadcast_text)
    await callback.answer()


@router.message(AdminStates.waiting_broadcast_text)
async def send_broadcast(message: Message, state: FSMContext) -> None:
    if not is_admin(message.from_user.id):
        return

    user_ids = await get_all_user_ids()
    await message.answer(f"⏳ {len(user_ids)} foydalanuvchiga yuborilmoqda...")

    sent, failed = 0, 0
    for user_id in user_ids:
        try:
            await message.copy_to(chat_id=user_id)
            sent += 1
        except Exception as e:
            logger.error(f"Xabar yuborishda xatolik (User ID: {user_id}): {e}")
            failed += 1
        await asyncio.sleep(0.05)

    await message.answer(f"✅ Yuborildi: {sent}\n❌ Yuborilmadi: {failed}")
    await state.clear()


# ---------- Kanallarni boshqarish ----------

@router.callback_query(F.data == "admin_channels")
async def show_channels(callback: CallbackQuery) -> None:
    if not is_admin(callback.from_user.id):
        return

    channels = await get_required_channels()
    text = "📡 Majburiy kanallar:\n\n" + ("\n".join(channels) if channels else "Hozircha kanal yo'q")
    
    with suppress(TelegramBadRequest):
        await callback.message.edit_text(text, reply_markup=channels_menu_keyboard(channels))
    await callback.answer()


@router.callback_query(F.data == "add_channel")
async def ask_new_channel(callback: CallbackQuery, state: FSMContext) -> None:
    if not is_admin(callback.from_user.id):
        return
    await callback.message.answer("Yangi kanal username'ini yuboring (masalan: @kanal_nomi):")
    await state.set_state(AdminStates.waiting_new_channel)
    await callback.answer()


@router.message(AdminStates.waiting_new_channel)
async def save_new_channel(message: Message, state: FSMContext) -> None:
    if not is_admin(message.from_user.id):
        return

    channel = message.text.strip()
    if not channel.startswith("@"):
        await message.answer("Kanal username '@' bilan boshlanishi kerak. Qaytadan yozing:")
        return

    await add_required_channel(channel)
    await message.answer(f"✅ {channel} qo'shildi.\n\n⚠️ Botni shu kanalda admin qilishni unutmang!")
    await state.clear()


@router.callback_query(F.data.startswith("remove_channel_"))
async def remove_channel(callback: CallbackQuery) -> None:
    if not is_admin(callback.from_user.id):
        return

    channel = callback.data.replace("remove_channel_", "")
    await remove_required_channel(channel)

    channels = await get_required_channels()
    with suppress(TelegramBadRequest):
        await callback.message.edit_text(
            f"✅ {channel} o'chirildi.\n\n📡 Majburiy kanallar:",
            reply_markup=channels_menu_keyboard(channels),
        )
    await callback.answer()