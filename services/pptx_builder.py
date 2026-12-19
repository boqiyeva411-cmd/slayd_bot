import io
import os
import uuid
import logging
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

from services.image_fetcher import fetch_pexels_image

logger = logging.getLogger(__name__)

# ============================================================
# 10 TA DIZAYN PALETASI (ORIGINAL)
# ============================================================

DESIGN_PALETTES = {
    "style_minimal": {
        "bg": RGBColor(255, 255, 255),
        "card_bg": RGBColor(248, 250, 252),
        "title": RGBColor(15, 23, 42),
        "text": RGBColor(71, 85, 105),
        "accent": RGBColor(37, 99, 235),
        "font": "Aptos",
    },
    "style_dark": {
        "bg": RGBColor(15, 23, 42),
        "card_bg": RGBColor(30, 41, 59),
        "title": RGBColor(248, 250, 252),
        "text": RGBColor(203, 213, 225),
        "accent": RGBColor(56, 189, 248),
        "font": "Aptos",
    },
    "style_business": {
        "bg": RGBColor(241, 245, 249),
        "card_bg": RGBColor(255, 255, 255),
        "title": RGBColor(30, 58, 138),
        "text": RGBColor(51, 65, 85),
        "accent": RGBColor(217, 119, 6),
        "font": "Aptos Display",
    },
    "style_fresh": {
        "bg": RGBColor(240, 253, 244),
        "card_bg": RGBColor(255, 255, 255),
        "title": RGBColor(20, 83, 45),
        "text": RGBColor(55, 65, 81),
        "accent": RGBColor(22, 163, 74),
        "font": "Aptos",
    },
    "style_creative": {
        "bg": RGBColor(250, 245, 255),
        "card_bg": RGBColor(255, 255, 255),
        "title": RGBColor(88, 28, 135),
        "text": RGBColor(75, 65, 85),
        "accent": RGBColor(147, 51, 234),
        "font": "Aptos Display",
    },
    "style_warm": {
        "bg": RGBColor(255, 247, 237),
        "card_bg": RGBColor(255, 255, 255),
        "title": RGBColor(124, 45, 18),
        "text": RGBColor(87, 83, 78),
        "accent": RGBColor(234, 88, 12),
        "font": "Aptos",
    },
    "style_ocean": {
        "bg": RGBColor(239, 246, 255),
        "card_bg": RGBColor(255, 255, 255),
        "title": RGBColor(30, 64, 175),
        "text": RGBColor(51, 65, 85),
        "accent": RGBColor(14, 165, 233),
        "font": "Aptos",
    },
    "style_soft": {
        "bg": RGBColor(253, 242, 248),
        "card_bg": RGBColor(255, 255, 255),
        "title": RGBColor(157, 23, 77),
        "text": RGBColor(88, 74, 84),
        "accent": RGBColor(236, 72, 153),
        "font": "Aptos",
    },
    "style_vintage": {
        "bg": RGBColor(255, 251, 235),
        "card_bg": RGBColor(254, 243, 199),
        "title": RGBColor(120, 53, 15),
        "text": RGBColor(69, 26, 3),
        "accent": RGBColor(180, 83, 9),
        "font": "Georgia",
    },
    "style_elegant": {
        "bg": RGBColor(250, 247, 255),
        "card_bg": RGBColor(255, 255, 255),
        "title": RGBColor(76, 29, 149),
        "text": RGBColor(71, 65, 85),
        "accent": RGBColor(202, 138, 4),
        "font": "Georgia",
    },
}

STORAGE_DIR = "storage"

# ============================================================
# ASOSIY PPTX BUILDER
# ============================================================

def _sync_build_pptx(
    content: dict,
    design: str,
    subject: str,
    user_id: int,
) -> str:
    os.makedirs(STORAGE_DIR, exist_ok=True)
    colors = DESIGN_PALETTES.get(design, DESIGN_PALETTES["style_minimal"])

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6]
    slides = content.get("slides", [])
    total_slides = len(slides)

    for index, slide_data in enumerate(slides):
        slide = prs.slides.add_slide(blank_layout)
        _apply_background(slide, colors["bg"])

        if index == 0:
            _build_title_slide(slide, slide_data, colors, design)
        else:
            _build_content_slide_sync(
                slide,
                slide_data,
                colors,
                design,
                index + 1,
                total_slides,
            )

    file_name = f"presentation_{user_id}_{uuid.uuid4().hex[:8]}.pptx"
    file_path = os.path.join(STORAGE_DIR, file_name)
    prs.save(file_path)
    return file_path


async def build_pptx(
    content: dict,
    design: str,
    subject: str,
    user_id: int,
) -> str:
    slides = content.get("slides", [])
    for slide_data in slides[1:]:
        image_query = slide_data.get("image_prompt") or slide_data.get("title", "")
        try:
            image_bytes = await fetch_pexels_image(image_query)
            slide_data["_image_bytes"] = image_bytes
        except Exception:
            slide_data["_image_bytes"] = None

    import asyncio
    return await asyncio.to_thread(_sync_build_pptx, content, design, subject, user_id)


# ============================================================
# BACKGROUND & DECORATIONS
# ============================================================

def _apply_background(slide, color: RGBColor) -> None:
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def _build_title_slide(slide, slide_data: dict, colors: dict, design: str) -> None:
    _add_title_decoration(slide, colors, design)

    textbox = slide.shapes.add_textbox(
        Inches(1.0), Inches(2.0), Inches(11.333), Inches(3.8)
    )
    tf = textbox.text_frame
    tf.word_wrap = True

    p_title = tf.paragraphs[0]
    p_title.text = slide_data.get("title", "")
    p_title.font.size = Pt(44)
    p_title.font.bold = True
    p_title.font.name = colors["font"]
    p_title.font.color.rgb = colors["title"]

    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(1.0), Inches(4.0), Inches(2.0), Inches(0.06)
    )
    line.fill.solid()
    line.fill.fore_color.rgb = colors["accent"]
    line.line.fill.background()

    content_blocks = slide_data.get("content", [])
    if content_blocks:
        p_sub = tf.add_paragraph()
        sub_texts = [
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content_blocks
        ]
        p_sub.text = " ".join(filter(None, sub_texts))
        p_sub.font.size = Pt(20)
        p_sub.font.name = colors["font"]
        p_sub.font.color.rgb = colors["text"]
        p_sub.space_before = Pt(30)


def _add_title_decoration(slide, colors: dict, design: str) -> None:
    if design == "style_creative":
        shape = slide.shapes.add_shape(
            MSO_SHAPE.OVAL, Inches(10.8), Inches(-0.7), Inches(3.2), Inches(3.2)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = colors["accent"]
        shape.fill.transparency = 0.2
        shape.line.fill.background()

    elif design == "style_elegant":
        shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(11.9), Inches(0), Inches(1.43), Inches(7.5)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = colors["accent"]
        shape.fill.transparency = 0.85
        shape.line.fill.background()

    elif design == "style_dark":
        shape = slide.shapes.add_shape(
            MSO_SHAPE.OVAL, Inches(10.7), Inches(5.7), Inches(3.5), Inches(3.5)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = colors["accent"]
        shape.fill.transparency = 0.85
        shape.line.fill.background()


# ============================================================
# CONTENT SLIDE
# ============================================================

def _build_content_slide_sync(
    slide, slide_data: dict, colors: dict, design: str, current_page: int, total_pages: int
) -> None:

    _add_title(slide, slide_data.get("title", ""), colors, design)
    image_bytes = slide_data.get("_image_bytes")

    if image_bytes:
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.2), Inches(6.8), Inches(4.5)
        )
        card.fill.solid()
        card.fill.fore_color.rgb = colors["card_bg"]
        card.line.fill.background()

        textbox = slide.shapes.add_textbox(
            Inches(1.0), Inches(2.4), Inches(6.4), Inches(4.1)
        )
        tf = textbox.text_frame
        tf.word_wrap = True

        _fill_bullets(tf, slide_data.get("content", []), colors, font_size=18)

        try:
            image_stream = io.BytesIO(image_bytes)
            slide.shapes.add_picture(
                image_stream,
                left=Inches(7.9),
                top=Inches(2.2),
                width=Inches(4.6),
                height=Inches(4.5),
            )
        except Exception as e:
            logger.error(f"Rasm joylashda xatolik: {e}")
    else:
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.2), Inches(11.733), Inches(4.5)
        )
        card.fill.solid()
        card.fill.fore_color.rgb = colors["card_bg"]
        card.line.fill.background()

        textbox = slide.shapes.add_textbox(
            Inches(1.2), Inches(2.5), Inches(10.933), Inches(3.9)
        )
        tf = textbox.text_frame
        tf.word_wrap = True

        _fill_bullets(tf, slide_data.get("content", []), colors, font_size=20)

    footer_box = slide.shapes.add_textbox(
        Inches(11.0), Inches(6.8), Inches(1.5), Inches(0.4)
    )
    tf_f = footer_box.text_frame
    p_f = tf_f.paragraphs[0]
    p_f.text = f"{current_page} / {total_pages}"
    p_f.font.size = Pt(12)
    p_f.font.name = colors["font"]
    p_f.font.color.rgb = colors["text"]


def _add_title(slide, title: str, colors: dict, design: str) -> None:
    textbox = slide.shapes.add_textbox(
        Inches(0.8), Inches(0.6), Inches(11.733), Inches(1.0)
    )
    tf = textbox.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.name = colors["font"]
    p.font.color.rgb = colors["title"]

    line_width = 1.2
    if design == "style_creative":
        line_width = 2.0
    elif design == "style_elegant":
        line_width = 1.8
    elif design == "style_minimal":
        line_width = 0.8

    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.7), Inches(line_width), Inches(0.04)
    )
    line.fill.solid()
    line.fill.fore_color.rgb = colors["accent"]
    line.line.fill.background()


def _fill_bullets(tf, content_blocks: list, colors: dict, font_size: int = 20) -> None:
    for i, block in enumerate(content_blocks):
        if isinstance(block, dict):
            heading = block.get("heading", "")
            text = block.get("text", "")
        else:
            heading = ""
            text = str(block)

        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()

        if heading:
            p.text = f"•   {heading}: {text}"
        else:
            p.text = f"•   {text}"

        p.font.size = Pt(font_size)
        p.font.name = colors["font"]
        p.font.color.rgb = colors["text"]
        p.space_after = Pt(14)