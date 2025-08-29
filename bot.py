import asyncio
import json
import logging
from pathlib import Path

try:
    from curl_cffi import requests
except ImportError:
    raise ImportError("Установи: pip install curl_cffi")

from portalsmp import update_auth, getGiveaways

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("parser.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

API_ID = YOUR_API_ID
API_HASH = "YOUR_API_HASH"

BASE_HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "ru,en;q=0.9,en-GB;q=0.8,en-US;q=0.7",
    "Origin": "https://portals-market.com",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36 Edg/139.0.0.0",
    "Sec-Ch-Ua": '"Not;A=Brand";v="99", "Microsoft Edge";v="139", "Chromium";v="139"',
    "Sec-Ch-Ua-Mobile": "?0",
    "Sec-Ch-Ua-Platform": '"Windows"',
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "Sec-Fetch-Storage-Access": "active",
    "Priority": "u=1, i",
    "Cookie": "_ym_uid=1755979684521854648; _ym_d=1755979684; _ym_isad=2; _ym_visorc=b"
}

OUT_FILE = Path("giveaways.json")

async def init_auth():
    logger = logging.getLogger(__name__)
    try:
        logger.info("Получение authData...")
        auth_data = await update_auth(API_ID, API_HASH)
        logger.info(f"authData получен: {auth_data[:50]}...")

        logger.info("Запрос списка розыгрышей...")
        giveaways = getGiveaways(status="active", offset=0, limit=50, authData=auth_data)
        logger.info(f"Получено розыгрышей: {len(giveaways)}")
        logger.debug(f"Содержимое giveaways: {giveaways}")

        if not giveaways:
            logger.warning("Нет доступных розыгрышей, соответствующих фильтрам")
            return

        with OUT_FILE.open('w', encoding='utf-8') as f:
            json.dump(giveaways, f, indent=2, ensure_ascii=False)
        logger.info(f"Розыгрыши сохранены в {OUT_FILE}")

        for giveaway in giveaways:
            logger.info(
                f"Розыгрыш: {giveaway['id']}, Начало: {giveaway['starts_at']}, "
                f"Статус: {giveaway['status']}"
            )
            for prize in giveaway.get('prizes', []):
                logger.info(
                    f"  Приз: {prize['nft_name']}, ID: {prize['nft_id']}, "
                    f"Floor Price: {prize['nft_floor_price']}"
                )

    except Exception as e:
        logger.error(f"Ошибка в init_auth: {e}")

async def main():
    await init_auth()

if __name__ == "__main__":
    asyncio.run(main())