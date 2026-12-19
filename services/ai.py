import json
import logging
import asyncio

from google import genai
from google.genai import types

from config import config

logger = logging.getLogger(__name__)


# ============================================================
# SPECIAL ERRORS
# ============================================================

class InsufficientDataError(ValueError):
    """
    Gemini mavzu bo'yicha ishonchli va yetarli ma'lumot
    topa olmagan holat uchun maxsus xatolik.
    """
    pass


# ============================================================
# GEMINI CLIENT
# ============================================================

client = genai.Client(
    api_key=config.gemini_api_key
)


# ============================================================
# GEMINI MODELS
# ============================================================

# Birinchi model asosiy model.
# Agar 503 / UNAVAILABLE bo'lsa, keyingi model sinab ko'riladi.
GEMINI_MODELS = [
    "gemini-3.6-flash",
    "gemini-3.5-flash",
    "gemini-2.5-flash",
]

MAX_RETRIES_PER_MODEL = 2


# ============================================================
# PRESENTATION PROMPT
# ============================================================

PRESENTATION_PROMPT = """
Sen professional prezentatsiya arxitektori va kontent strategisan.

Quyidagi mavzu bo'yicha SLIDE_COUNT ta slaydlik
professional prezentatsiya yarat.

MAVZU:
"TOPIC"

FAN / SOHA:
"SUBJECT"

MAQSAD:
Prezentatsiya yuzaki emas, mazmunli, tushunarli va
vizual jihatdan qulay bo'lishi kerak.

Tanlangan fan yoki sohani albatta hisobga ol.
Mavzuni aynan shu fan yoki soha nuqtai nazaridan
yoritishga harakat qil.

ASOSIY TALABLAR:

1. PREZENTATSIYA STRUKTURASI

- Birinchi slayd — TITLE SLIDE.
- Birinchi slaydda mavzuning asosiy g'oyasi qisqa va kuchli
  tarzda berilsin.
- O'rta slaydlar mavzuni mantiqiy ketma-ketlikda ochib bersin.
- Oxirgi slayd — XULOSA yoki THANK YOU.
- Slaydlar orasida takroriy mazmun bo'lmasin.
- Har bir slayd oldingi va keyingi slayd bilan mantiqan bog'liq bo'lsin.
- Aynan SLIDE_COUNT ta slayd yarat.

2. SLIDE TYPES

Har bir slayd uchun mos "slide_type" tanla.

Ruxsat etilgan qiymatlar:

- "title"
- "content"
- "concept"
- "timeline"
- "comparison"
- "process"
- "advantages"
- "challenges"
- "statistics"
- "conclusion"
- "thank_you"

Bir xil slide_type'ni ketma-ket haddan tashqari ko'p ishlatma.

Mavzuga mos keladigan layoutlardan foydalan.
Har bir slaydni faqat oddiy content slaydiga aylantirma.

3. MATN MIQDORI

Oddiy content slide uchun:

- 3 ta content block yarat.
- Har bir block'da qisqa heading bo'lsin.
- Har bir block'da 1-2 ta mazmunli jumla bo'lsin.
- Har bir jumla foydali ma'lumot bersin.
- Juda qisqa, umumiy yoki mazmunsiz gaplardan foydalanma.

Muhim:

- Slaydni uzun maqolaga aylantirma.
- Lekin faqat 3 ta qisqa bullet bilan ham cheklanma.

Umumiy maqsad:

Har bir asosiy slaydda taxminan 40-80 so'zlik
mazmun bo'lsin.

4. KEY MESSAGE

Har bir slaydda "key_message" bo'lishi kerak.

Bu slaydning eng muhim g'oyasini
1 ta qisqa jumlada ifodalasin.

5. CONTENT BLOCKS

Har bir content block quyidagicha bo'lsin:

{
  "heading": "Qisqa sarlavha",
  "text": "Mazmunli tushuntirish."
}

Oddiy content slaydlarda odatda 3 ta block ishlat.

Agar mavzu talab qilsa 2 yoki 4 ta block ishlatish mumkin.

6. RASMLAR

Har bir slayd uchun Pexels API orqali rasm qidirishga
mos bo'lgan "image_prompt" yarat.

image_prompt:

- FAQAT INGLIZ TILIDA bo'lsin.
- 2-5 ta so'zdan iborat bo'lsin.
- Mavzuga bevosita aloqador bo'lsin.
- Umumiy "business", "technology" kabi juda keng
  keywordlardan imkon qadar qoch.
- Real fotografiya qidirishga mos bo'lsin.
- Mavzuning tarixiy, tibbiy, texnologik yoki boshqa
  xususiyatiga mos konkret qidiruv so'zlari ishlat.

Masalan:

"AI graphic designer"

"medical artificial intelligence"

"modern business meeting"

"historical architecture"

"Timurid architecture Samarkand"

7. TITLE SLIDE

Birinchi slaydda:

- title
- key_message
- content

bo'lishi mumkin, lekin matn juda ko'p bo'lmasin.

Title slide uchun qisqa va kuchli mazmun yarat.

8. TIMELINE

Agar slide_type = "timeline" bo'lsa,
content ichidagi blocklar vaqt bosqichlarini ifodalasin.

Masalan:

{
  "heading": "2010",
  "text": "Muhim rivojlanish..."
}

9. COMPARISON

Agar slide_type = "comparison" bo'lsa,
content ikki tomonning farqlarini tushuntirishga mos
bo'lsin.

10. PROCESS

Agar slide_type = "process" bo'lsa,
content bosqichma-bosqich jarayonni ifodalasin.

11. ADVANTAGES

Agar slide_type = "advantages" bo'lsa,
content mavzuning asosiy afzalliklarini ko'rsatsin.

12. CHALLENGES

Agar slide_type = "challenges" bo'lsa,
content mavzuga tegishli muammolar, cheklovlar yoki
xavflarni ko'rsatsin.

13. CONCEPT

Agar slide_type = "concept" bo'lsa,
asosiy tushuncha yoki g'oyani sodda va tushunarli
tarzda tushuntir.

14. STATISTICS

Agar aniq statistik ma'lumot berish uchun yetarli asos
bo'lmasa, statistik raqamlarni o'ylab topma.

Agar statistik ma'lumot ishonchli asosga ega bo'lmasa,
raqam o'rniga sifatli tushuntirish ber.

15. FAKTLAR

Soxta fakt, uydirma statistika yoki mavjud bo'lmagan
manbalarni yaratma.

Aniq ma'lumotga ishonching bo'lmasa,
uni fakt sifatida ko'rsatma.

Juda muhim:

- Mavjud bo'lmagan shaxsni mavjud deb ko'rsatma.
- Mavjud bo'lmagan tashkilot yoki kompaniyani yaratma.
- Shaxsning tarjimai holini taxmin qilib yozma.
- Tug'ilgan sana, lavozim, kasb, ish joyi, mukofot,
  ilmiy daraja yoki boshqa biografik ma'lumotlarni
  taxmin qilib yozma.
- Faqat ism yoki familiyaga qarab shaxsni aniqlama.
- Bir xil yoki o'xshash ismli mashhur boshqa shaxsning
  ma'lumotlarini aralashtirma.
- Mavzu nomidan kelib chiqib faktlarni o'zing yaratma.
- Ishonchsiz ma'lumotni fakt sifatida taqdim etma.

16. MA'LUMOT YETARLILIGINI TEKSHIRISH

Prezentatsiya yaratishdan oldin mavzu bo'yicha
ishonchli ma'lumot yetarliligini bahola.

Agar mavzu konkret shaxs, tashkilot, kompaniya,
mahsulot, tarixiy voqea yoki boshqa konkret obyekt
haqida bo'lsa, obyektni avval aniq identifikatsiya qil.

Agar obyektni ishonchli identifikatsiya qila olmasang,
prezentatsiya yaratma.

Agar mavzu bo'yicha prezentatsiyani mazmunli va
faktlarga asoslangan tarzda yaratish uchun me'yordagidek
ishonchli ma'lumot bo'lmasa, prezentatsiya yaratma.

Bunday holatda:

{
  "status": "insufficient_data",
  "message": "Bu mavzu bo'yicha ishonchli va yetarli ma'lumot topilmadi."
}

JSONni qaytar.

Agar ma'lumot yetarli bo'lsa:

{
  "status": "ok",
  "slides": [...]
}

JSONni qaytar.

Muhim:

Agar shaxs yoki obyekt haqida ma'lumot yetarli bo'lmasa,
bo'sh joylarni taxmin, umumiy bilim yoki boshqa shaxsning
ma'lumotlari bilan to'ldirma.

Mavzu nomiga o'xshash boshqa mashhur shaxsni tanlama.

Agar ikki yoki undan ortiq ehtimoliy shaxs mavjud bo'lsa
va qaysi biri nazarda tutilgani aniq bo'lmasa,
"insufficient_data" qaytar.

17. TIL (JUDA MUHIM!)

Prezentatsiyaning BARCHA matnlari (title, key_message, content'dagi heading va text)
QAT'IY RAVISHDA quyidagi tilda bo'lishi SHART:

TARGET_LANGUAGE

Agarda kiritilgan mavzu yoki fan nomi boshqa tilda yozilgan bo'lsa ham, siz prezentatsiya
matnlarini to'liqligicha TARGET_LANGUAGE tiliga tarjima va moslashtirib taqdim etishingiz shart!

Faqatgina "image_prompt" har doim INGLIZ TILIDA bo'lishi kerak.

18. PROFESSIONAL USLUB

- Aniq
- Tushunarli
- Professional
- Mantiqiy
- Takrorlanishsiz
- Vizual prezentatsiyaga mos
- Keraksiz uzun jumlalarsiz
- Mazmunli
- O'quvchi uchun tushunarli

19. JSON QOIDALARI

Agar status = "ok" bo'lsa, har bir slayd quyidagi
maydonlarga ega bo'lishi kerak:

- title
- slide_type
- key_message
- content
- image_prompt

content har doim array bo'lishi kerak.

content ichidagi har bir element:

{
  "heading": "Qisqa sarlavha",
  "text": "Mazmunli tushuntirish."
}

Agar status = "insufficient_data" bo'lsa,
slides yaratma.

20. FAQAT JSON QAYTAR

Hech qanday izoh, markdown yoki qo'shimcha matn yozma.

Agar ma'lumot yetarli bo'lmasa:

{
  "status": "insufficient_data",
  "message": "Bu mavzu bo'yicha ishonchli va yetarli ma'lumot topilmadi."
}

Agar ma'lumot yetarli bo'lsa:

{
  "status": "ok",
  "slides": [
    {
      "title": "Slayd sarlavhasi",
      "slide_type": "content",
      "key_message": "Slaydning asosiy g'oyasi.",
      "content": [
        {
          "heading": "Birinchi jihat",
          "text": "Birinchi jihatning mazmunli tushuntirishi."
        },
        {
          "heading": "Ikkinchi jihat",
          "text": "Ikkinchi jihatning mazmunli tushuntirishi."
        },
        {
          "heading": "Uchinchi jihat",
          "text": "Uchinchi jihatning mazmunli tushuntirishi."
        }
      ],
      "image_prompt": "english photo search keywords"
    }
  ]
}
"""


# ============================================================
# GENERATE PRESENTATION CONTENT
# ============================================================

async def generate_presentation_content(
    topic: str,
    slide_count: int,
    subject: str = "Umumiy / neytral",
    language: str = "uz",
) -> dict:

    # ========================================================
    # MAP LANGUAGE CODE TO EXPLICIT LANGUAGE NAME
    # ========================================================

    lang_names = {
        "uz": "O'zbek tili (Uzbek language)",
        "ru": "Русский язык (Russian language)",
        "en": "English language",
    }

    target_lang = lang_names.get(
        language,
        "O'zbek tili (Uzbek language)"
    )

    # ========================================================
    # BUILD PROMPT
    # ========================================================

    prompt = (
        PRESENTATION_PROMPT
        .replace("TOPIC", topic)
        .replace("SLIDE_COUNT", str(slide_count))
        .replace("SUBJECT", subject)
        .replace("TARGET_LANGUAGE", target_lang)
    )

    raw_text = ""

    # ========================================================
    # TRY GEMINI MODELS
    # ========================================================

    last_error = None

    for model_name in GEMINI_MODELS:

        for attempt in range(1, MAX_RETRIES_PER_MODEL + 1):

            try:

                logger.info(
                    "Gemini request: model=%s attempt=%s/%s",
                    model_name,
                    attempt,
                    MAX_RETRIES_PER_MODEL,
                )

                # ====================================================
                # GEMINI REQUEST
                # ====================================================

                response = await client.aio.models.generate_content(
                    model=model_name,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json"
                    ),
                )

                # ====================================================
                # RESPONSE TEXT
                # ====================================================

                if not response.text:
                    raise ValueError(
                        "Gemini bo'sh javob qaytardi"
                    )

                raw_text = response.text.strip()

                # ====================================================
                # JSON PARSE
                # ====================================================

                data = json.loads(raw_text)

                if not isinstance(data, dict):
                    raise ValueError(
                        "Gemini noto'g'ri JSON obyekt qaytardi"
                    )

                # ====================================================
                # DATA STATUS
                # ====================================================

                status = data.get("status")

                # Gemini mavzu bo'yicha yetarli ishonchli
                # ma'lumot topa olmagan bo'lsa
                if status == "insufficient_data":

                    message = str(
                        data.get(
                            "message",
                            "Bu mavzu bo'yicha ishonchli va yetarli "
                            "ma'lumot topilmadi."
                        )
                    ).strip()

                    raise InsufficientDataError(message)

                # Faqat "ok" statusli javobni qabul qilamiz
                if status != "ok":
                    raise ValueError(
                        "Gemini javobida noto'g'ri status mavjud"
                    )

                # ====================================================
                # BASIC VALIDATION
                # ====================================================

                if "slides" not in data:
                    raise ValueError(
                        "Gemini javobida 'slides' mavjud emas"
                    )

                slides = data["slides"]

                if not isinstance(slides, list) or not slides:
                    raise ValueError(
                        "Gemini slaydlar ro'yxatini qaytarmadi"
                    )

                # ====================================================
                # SLIDE COUNT VALIDATION
                # ====================================================

                if len(slides) != slide_count:
                    raise ValueError(
                        f"AI {slide_count} ta slayd o'rniga "
                        f"{len(slides)} ta slayd qaytardi"
                    )

                # ====================================================
                # ALLOWED SLIDE TYPES
                # ====================================================

                allowed_slide_types = {
                    "title",
                    "content",
                    "concept",
                    "timeline",
                    "comparison",
                    "process",
                    "advantages",
                    "challenges",
                    "statistics",
                    "conclusion",
                    "thank_you",
                }

                # ====================================================
                # SLIDE VALIDATION
                # ====================================================

                for index, slide in enumerate(slides):

                    slide_number = index + 1

                    if not isinstance(slide, dict):
                        raise ValueError(
                            f"{slide_number}-slayd noto'g'ri formatda"
                        )

                    # ------------------------------------------------
                    # TITLE
                    # ------------------------------------------------

                    if not slide.get("title"):
                        raise ValueError(
                            f"{slide_number}-slaydda title mavjud emas"
                        )

                    # ------------------------------------------------
                    # SLIDE TYPE
                    # ------------------------------------------------

                    slide_type = slide.get(
                        "slide_type",
                        "content"
                    )

                    if slide_type not in allowed_slide_types:
                        slide["slide_type"] = "content"

                    # ------------------------------------------------
                    # CONTENT
                    # ------------------------------------------------

                    if "content" not in slide:
                        slide["content"] = []

                    if not isinstance(
                        slide["content"],
                        list,
                    ):
                        raise ValueError(
                            f"{slide_number}-slayd content noto'g'ri"
                        )

                    # ------------------------------------------------
                    # NORMALIZE CONTENT
                    # ------------------------------------------------

                    normalized_content = []

                    for block in slide["content"]:

                        if not isinstance(block, dict):
                            continue

                        heading = str(
                            block.get(
                                "heading",
                                "",
                            )
                        ).strip()

                        text = str(
                            block.get(
                                "text",
                                "",
                            )
                        ).strip()

                        if heading or text:
                            normalized_content.append(
                                {
                                    "heading": heading,
                                    "text": text,
                                }
                            )

                    slide["content"] = normalized_content

                    # ------------------------------------------------
                    # KEY MESSAGE
                    # ------------------------------------------------

                    if not slide.get("key_message"):
                        slide["key_message"] = ""

                    # ------------------------------------------------
                    # IMAGE PROMPT
                    # ------------------------------------------------

                    if not slide.get("image_prompt"):
                        slide["image_prompt"] = str(
                            slide.get(
                                "title",
                                "",
                            )
                        )

                    # ------------------------------------------------
                    # STRING NORMALIZATION
                    # ------------------------------------------------

                    slide["title"] = str(
                        slide["title"]
                    ).strip()

                    slide["key_message"] = str(
                        slide["key_message"]
                    ).strip()

                    slide["image_prompt"] = str(
                        slide["image_prompt"]
                    ).strip()

                # ====================================================
                # FIRST SLIDE
                # ====================================================

                slides[0]["slide_type"] = "title"

                # ====================================================
                # LAST SLIDE
                # ====================================================

                if slides[-1]["slide_type"] not in {
                    "conclusion",
                    "thank_you",
                }:
                    slides[-1]["slide_type"] = "conclusion"

                # ====================================================
                # SUCCESS
                # ====================================================

                logger.info(
                    "Gemini muvaffaqiyatli javob berdi: model=%s",
                    model_name,
                )

                return data

            # ========================================================
            # INSUFFICIENT DATA
            # ========================================================

            except InsufficientDataError:
                raise

            # ========================================================
            # JSON ERROR
            # ========================================================

            except json.JSONDecodeError:

                logger.error(
                    "Gemini JSON formatida javob bermadi: %s",
                    raw_text[:500],
                )

                raise ValueError(
                    "AI javobini o'qib bo'lmadi, "
                    "qayta urinib ko'ring"
                )

            # ========================================================
            # VALUE ERROR
            # ========================================================

            except ValueError:
                raise

            # ========================================================
            # GEMINI API ERROR
            # ========================================================

            except Exception as e:

                last_error = e

                error_text = str(e)

                # 503 / UNAVAILABLE
                is_503 = (
                    "503" in error_text
                    or "UNAVAILABLE" in error_text
                    or "high demand" in error_text.lower()
                )

                if is_503:

                    logger.warning(
                        "Gemini model vaqtincha unavailable: "
                        "model=%s attempt=%s/%s",
                        model_name,
                        attempt,
                        MAX_RETRIES_PER_MODEL,
                    )

                    # Oxirgi urinish bo'lmasa kutamiz
                    if attempt < MAX_RETRIES_PER_MODEL:

                        wait_time = 2 ** attempt

                        logger.info(
                            "Gemini qayta urinadi: %s soniya...",
                            wait_time,
                        )

                        await asyncio.sleep(wait_time)

                        continue

                    # Bu model ishlamadi → keyingi modelga o'tamiz
                    logger.warning(
                        "Model ishlamadi, keyingi model sinab ko'riladi: %s",
                        model_name,
                    )

                    break

                # Boshqa xatolar
                logger.exception(
                    "Gemini API xatolik: model=%s error=%s",
                    model_name,
                    e,
                )

                raise

    # ============================================================
    # ALL MODELS FAILED
    # ============================================================

    logger.error(
        "Barcha Gemini modellari ishlamadi. Oxirgi xatolik: %s",
        last_error,
    )

    raise RuntimeError(
        "Gemini hozircha javob bera olmayapti. "
        "Bir necha daqiqadan keyin qayta urinib ko'ring."
    )