import logging
import aiohttp
from config import config

logger = logging.getLogger(__name__)


async def fetch_pexels_image(query: str) -> bytes | None:
    """Pexels API orqali rasm qidiradi va bayt shaklida qaytaradi"""
    if not config.pexels_api_key or not query:
        return None

    # 1. Asosiy so'rov bo'yicha qidiramiz
    image_bytes = await _search_pexels(query)
    if image_bytes:
        return image_bytes

    # 2. FALLBACK: Aniq ibora bo'yicha topilmasa, faqat birinchi 1-2 ta so'zni olib qidiramiz
    simplified_query = " ".join(query.split()[:2])
    if simplified_query and simplified_query != query:
        logger.info("Qayta qidiruv (soddalashtirilgan): %s", simplified_query)
        return await _search_pexels(simplified_query)

    return None


async def _search_pexels(search_term: str) -> bytes | None:
    url = "https://api.pexels.com/v1/search"
    headers = {"Authorization": config.pexels_api_key}
    params = {
        "query": search_term,
        "per_page": 1,
        "orientation": "landscape"
    }

    timeout = aiohttp.ClientTimeout(total=8)

    try:
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, headers=headers, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    photos = data.get("photos", [])
                    if photos:
                        image_url = photos[0]["src"]["medium"]
                        async with session.get(image_url) as img_resp:
                            if img_resp.status == 200:
                                return await img_resp.read()
    except Exception as e:
        logger.warning("Pexels qidiruvida xatolik (%s): %s", search_term, e)

    return None