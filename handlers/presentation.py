import os
import logging

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    CallbackQuery,
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    FSInputFile,
)

try:
    from google.genai.errors import ClientError
except ImportError:
    ClientError = Exception

from services.ai import (
    generate_presentation_content,
    InsufficientDataError,
)
from services.pptx_builder import build_pptx
from services.subscription import (
    check_subscription,
    get_subscription_keyboard,
)
from database.db import get_user_language, add_slides_count
from locales import get_text, LOCALES

router = Router()
logger = logging.getLogger(__name__)


# ============================================================
# FSM STATES
# ============================================================

class PresentationStates(StatesGroup):
    waiting_topic = State()
    waiting_slide_count = State()
    waiting_subject = State()
    waiting_design = State()


# ============================================================
# KEYBOARDS
# ============================================================

def subject_keyboard(lang: str) -> InlineKeyboardMarkup:
    subjects = LOCALES.get(lang, LOCALES["uz"])["subjects"]
    buttons = [
        [
            InlineKeyboardButton(text=subjects["subject_it"], callback_data="subject_it"),
            InlineKeyboardButton(text=subjects["subject_medicine"], callback_data="subject_medicine"),
        ],
        [
            InlineKeyboardButton(text=subjects["subject_business"], callback_data="subject_business"),
            InlineKeyboardButton(text=subjects["subject_history"], callback_data="subject_history"),
        ],
        [
            InlineKeyboardButton(text=subjects["subject_science"], callback_data="subject_science"),
            InlineKeyboardButton(text=subjects["subject_general"], callback_data="subject_general"),
        ],
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


DESIGN_STYLES = {
    "style_minimal": "Minimal (oq fon, sodda)",
    "style_dark": "Dark (qora fon, yorqin matn)",
    "style_business": "Business (ko‘k-kulrang, rasmiy)",
    "style_fresh": "Fresh (yashil, tabiiy)",
    "style_creative": "Creative (binafsha, ijodiy)",
    "style_warm": "Warm (to‘q sariq, iliq)",
    "style_ocean": "Ocean (ko‘k, sokin)",
    "style_soft": "Soft (pushti, muloyim)",
    "style_vintage": "Vintage (jigarrang, klassik)",
    "style_elegant": "Elegant (binafsha-oltin, nafis)",
}


def design_keyboard() -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(text=label, callback_data=code)]
        for code, label in DESIGN_STYLES.items()
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def after_presentation_keyboard(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=get_text(lang, "btn_again"), callback_data="create_presentation_again")],
            [InlineKeyboardButton(text=get_text(lang, "btn_main_menu"), callback_data="presentation_main_menu")],
        ]
    )


def insufficient_data_keyboard(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=get_text(lang, "btn_retry_topic"), callback_data="retry_presentation_topic")],
            [InlineKeyboardButton(text=get_text(lang, "btn_main_menu"), callback_data="presentation_main_menu")],
        ]
    )


# ============================================================
# HANDLERS
# ============================================================

@router.message(Command("slayd"))
@router.message(F.text.in_({
    "✨ Create AI presentation", "✨ Taqdimot yaratish", "Slayd tayyorlash", "✨ Создать презентацию"
}))
async def cmd_start_presentation_msg(message: Message, state: FSMContext) -> None:
    lang = await get_user_language(message.from_user.id)
    is_subscribed = await check_subscription(message.bot, message.from_user.id)
    if not is_subscribed:
        await message.answer(
            get_text(lang, "sub_required"),
            reply_markup=await get_subscription_keyboard(),
        )
        return

    await state.clear()
    await message.answer(get_text(lang, "enter_topic"))
    await state.set_state(PresentationStates.waiting_topic)


@router.callback_query(F.data == "create_presentation")
async def start_presentation_cb(callback: CallbackQuery, state: FSMContext) -> None:
    lang = await get_user_language(callback.from_user.id)
    is_subscribed = await check_subscription(callback.bot, callback.from_user.id)
    if not is_subscribed:
        await callback.answer(get_text(lang, "sub_alert"), show_alert=True)
        await callback.message.answer(
            get_text(lang, "sub_required"),
            reply_markup=await get_subscription_keyboard(),
        )
        return

    await state.clear()
    await callback.message.answer(get_text(lang, "enter_topic"))
    await state.set_state(PresentationStates.waiting_topic)
    await callback.answer()


@router.callback_query(F.data == "create_presentation_again")
async def create_presentation_again(callback: CallbackQuery, state: FSMContext) -> None:
    lang = await get_user_language(callback.from_user.id)
    await state.clear()
    is_subscribed = await check_subscription(callback.bot, callback.from_user.id)
    if not is_subscribed:
        await callback.answer(get_text(lang, "sub_alert"), show_alert=True)
        await callback.message.answer(
            get_text(lang, "sub_required"),
            reply_markup=await get_subscription_keyboard(),
        )
        return

    await callback.message.answer(get_text(lang, "enter_topic_retry"))
    await state.set_state(PresentationStates.waiting_topic)
    await callback.answer()


@router.callback_query(F.data == "retry_presentation_topic")
async def retry_presentation_topic(callback: CallbackQuery, state: FSMContext) -> None:
    lang = await get_user_language(callback.from_user.id)
    is_subscribed = await check_subscription(callback.bot, callback.from_user.id)
    if not is_subscribed:
        await state.clear()
        await callback.answer(get_text(lang, "sub_alert"), show_alert=True)
        await callback.message.answer(
            get_text(lang, "sub_required"),
            reply_markup=await get_subscription_keyboard(),
        )
        return

    await state.clear()
    await state.set_state(PresentationStates.waiting_topic)
    await callback.message.answer(get_text(lang, "enter_topic_retry"))
    await callback.answer()


@router.callback_query(F.data == "presentation_main_menu")
async def presentation_main_menu(callback: CallbackQuery, state: FSMContext) -> None:
    lang = await get_user_language(callback.from_user.id)
    await state.clear()
    is_subscribed = await check_subscription(callback.bot, callback.from_user.id)
    if not is_subscribed:
        await callback.answer(get_text(lang, "sub_alert"), show_alert=True)
        await callback.message.answer(
            get_text(lang, "sub_required"),
            reply_markup=await get_subscription_keyboard(),
        )
        return

    from handlers.menu import show_main_menu
    await show_main_menu(callback.message, lang)
    await callback.answer()


@router.message(PresentationStates.waiting_topic)
async def get_topic(message: Message, state: FSMContext) -> None:
    lang = await get_user_language(message.from_user.id)
    is_subscribed = await check_subscription(message.bot, message.from_user.id)
    if not is_subscribed:
        await state.clear()
        await message.answer(
            get_text(lang, "sub_required"),
            reply_markup=await get_subscription_keyboard(),
        )
        return

    if not message.text:
        await message.answer(get_text(lang, "text_only"))
        return

    topic = message.text.strip()
    if len(topic) < 3:
        await message.answer(get_text(lang, "topic_too_short"))
        return

    await state.update_data(topic=topic)
    await message.answer(get_text(lang, "enter_slide_count"))
    await state.set_state(PresentationStates.waiting_slide_count)


@router.message(PresentationStates.waiting_slide_count)
async def get_slide_count(message: Message, state: FSMContext) -> None:
    lang = await get_user_language(message.from_user.id)
    is_subscribed = await check_subscription(message.bot, message.from_user.id)
    if not is_subscribed:
        await state.clear()
        await message.answer(
            get_text(lang, "sub_required"),
            reply_markup=await get_subscription_keyboard(),
        )
        return

    if not message.text or not message.text.isdigit():
        await message.answer(get_text(lang, "invalid_slide_count"))
        return

    slide_count = int(message.text)
    if not 5 <= slide_count <= 20:
        await message.answer(get_text(lang, "invalid_slide_count"))
        return

    await state.update_data(slide_count=slide_count)
    await message.answer(get_text(lang, "select_subject"), reply_markup=subject_keyboard(lang))
    await state.set_state(PresentationStates.waiting_subject)


@router.callback_query(PresentationStates.waiting_subject, F.data.startswith("subject_"))
async def get_subject(callback: CallbackQuery, state: FSMContext) -> None:
    lang = await get_user_language(callback.from_user.id)
    is_subscribed = await check_subscription(callback.bot, callback.from_user.id)
    if not is_subscribed:
        await state.clear()
        await callback.answer(get_text(lang, "sub_alert"), show_alert=True)
        await callback.message.answer(
            get_text(lang, "sub_required"),
            reply_markup=await get_subscription_keyboard(),
        )
        return

    subject_code = callback.data.replace("subject_", "")
    await state.update_data(subject=subject_code)
    await callback.message.edit_text(get_text(lang, "select_design"), reply_markup=design_keyboard())
    await state.set_state(PresentationStates.waiting_design)
    await callback.answer()


@router.callback_query(PresentationStates.waiting_design, F.data.in_(DESIGN_STYLES.keys()))
async def get_design_and_generate(callback: CallbackQuery, state: FSMContext) -> None:
    lang = await get_user_language(callback.from_user.id)
    is_subscribed = await check_subscription(callback.bot, callback.from_user.id)
    if not is_subscribed:
        await state.clear()
        await callback.answer(get_text(lang, "sub_alert"), show_alert=True)
        await callback.message.answer(
            get_text(lang, "sub_required"),
            reply_markup=await get_subscription_keyboard(),
        )
        return

    await state.update_data(design=callback.data)
    data = await state.get_data()
    await callback.answer()

    status_message = await callback.message.answer(
        get_text(
            lang,
            "generating",
            topic=data['topic'],
            count=data['slide_count'],
            design=DESIGN_STYLES.get(data['design'], 'Noma’lum'),
        )
    )

    file_path = None

    try:
        is_subscribed = await check_subscription(callback.bot, callback.from_user.id)
        if not is_subscribed:
            await state.clear()
            try:
                await status_message.edit_text(
                    get_text(lang, "sub_cancelled"),
                    reply_markup=await get_subscription_keyboard(),
                )
            except Exception:
                await callback.message.answer(
                    get_text(lang, "sub_required"),
                    reply_markup=await get_subscription_keyboard(),
                )
            return

        subjects = LOCALES.get(lang, LOCALES["uz"])["subjects"]
        subject_text = subjects.get(f"subject_{data.get('subject', 'general')}", subjects["subject_general"])

        # 1. Gemini AI orqali kontent shakllantirish (language berildi)
        content = await generate_presentation_content(
            topic=data["topic"],
            slide_count=data["slide_count"],
            subject=subject_text,
            language=lang,
        )

        # 2. Asinxron ravishda PPTX yig'ish (thread mezonida)
        file_path = await build_pptx(
            content=content,
            design=data["design"],
            subject=data.get("subject", "general"),
            user_id=callback.from_user.id,
        )

        try:
            await status_message.edit_text(get_text(lang, "ready_sending"))
        except Exception:
            pass

        await callback.message.answer_document(
            FSInputFile(file_path),
            caption=f"📊 {data['topic']}",
        )

        await add_slides_count(data["slide_count"])

        await callback.message.answer(
            get_text(lang, "success"),
            reply_markup=after_presentation_keyboard(lang),
        )

    except InsufficientDataError:
        logger.warning("Ma'lumot yetarli emas: user_id=%s, topic=%s", callback.from_user.id, data.get("topic"))
        msg = get_text(lang, "err_insufficient")
        try:
            await status_message.edit_text(msg, reply_markup=insufficient_data_keyboard(lang))
        except Exception:
            await callback.message.answer(msg, reply_markup=insufficient_data_keyboard(lang))

    except ClientError as e:
        logger.error("Gemini API ClientError: user_id=%s, error=%s", callback.from_user.id, str(e))
        msg = get_text(lang, "err_api_limit")
        try:
            await status_message.edit_text(msg, reply_markup=insufficient_data_keyboard(lang))
        except Exception:
            await callback.message.answer(msg, reply_markup=insufficient_data_keyboard(lang))

    except Exception:
        logger.exception("Taqdimot yaratishda xatolik: user_id=%s", callback.from_user.id)
        msg = get_text(lang, "err_general")
        try:
            await status_message.edit_text(msg)
        except Exception:
            await callback.message.answer(msg)

    finally:
        if file_path and os.path.exists(file_path):
            try:
                os.remove(file_path)
            except Exception:
                logger.exception("Vaqtincha fayl o‘chirilmadi: %s", file_path)
        await state.clear()