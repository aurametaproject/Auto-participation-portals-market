# main.py

import asyncio
import json
import logging
from pathlib import Path

try:
    from curl_cffi import requests
except ImportError:
    raise ImportError("Модуль curl_cffi не установлен. Установите его с помощью: pip install curl_cffi")

from pyrogram import Client
from pyrogram.errors import ChannelInvalid, ChannelPrivate, FloodWait, RPCError
from portalsmp import update_auth

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("userbot.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

API_ID = YOUR_API_ID
API_HASH = "YOUR_API_HASH"

JSON_FILE = Path("giveaways.json")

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


async def main():
    if not JSON_FILE.exists():
        logging.error(f"JSON-файл не найден: {JSON_FILE}")
        return

    try:
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            giveaways = json.load(f)
        if not isinstance(giveaways, list):
            raise ValueError("JSON должен содержать список розыгрышей")
        logging.info(f"Загружено {len(giveaways)} розыгрышей из {JSON_FILE}")
    except (json.JSONDecodeError, ValueError) as e:
        logging.error(f"Ошибка загрузки JSON: {e}")
        return

    client = Client("userbot", api_id=API_ID, api_hash=API_HASH)

    async with client:
        try:
            auth_data = await update_auth(API_ID, API_HASH)
            logging.info("AuthData успешно получена")
        except Exception as e:
            logging.error(f"Ошибка получения authData: {e}")
            return

        for idx, giveaway in enumerate(giveaways, start=1):
            giveaway_id = giveaway.get("id")
            channels = giveaway.get("channels", [])

            if not giveaway_id:
                logging.warning(f"Розыгрыш #{idx}: Отсутствует ID, пропускаем")
                continue

            if channels:
                logging.info(f"Розыгрыш #{idx} ({giveaway_id}): Подписка на {len(channels)} каналов")
                for channel in channels:
                    username = channel.get("username")
                    title = channel.get("title", "Неизвестно")

                    if not username:
                        logging.warning(f"Канал без username: {channel}, пропускаем")
                        continue

                    try:
                        await client.join_chat(username)
                        logging.info(f"Подписан на @{username} ({title})")
                        await asyncio.sleep(3)
                    except FloodWait as e:
                        logging.warning(f"FloodWait @{username}: ждем {e.value} сек")
                        await asyncio.sleep(e.value)
                    except (ChannelInvalid, ChannelPrivate) as e:
                        logging.error(f"Канал @{username} недоступен: {e}")
                    except RPCError as e:
                        logging.error(f"RPC ошибка @{username}: {e}")
                    except Exception as e:
                        logging.error(f"Неизвестная ошибка @{username}: {e}")

                    await asyncio.sleep(2)

            url = f"https://portals-market.com/api/giveaways/{giveaway_id}/requirements"
            headers = BASE_HEADERS.copy()
            headers["Authorization"] = auth_data
            headers["Referer"] = f"https://portals-market.com/giveaway/{giveaway_id}?ended=false&creator=false"

            try:
                response = requests.get(url, headers=headers, impersonate="chrome110")
                if response.status_code == 200:
                    try:
                        response_json = response.json()
                        logging.info(f"Розыгрыш #{idx} ({giveaway_id}): requirements OK: {response_json}")

                        if response_json.get("can_participate") and not response_json.get("is_already_participating"):
                            participate_url = f"https://portals-market.com/api/giveaways/{giveaway_id}/join"
                            try:
                                participate_response = requests.post(participate_url, headers=headers, impersonate="chrome110")

                                if participate_response.status_code in (200, 201, 204):
                                    if participate_response.status_code == 204:
                                        logging.info(f"Розыгрыш #{idx} ({giveaway_id}): Участие успешно зарегистрировано (204)")
                                    else:
                                        try:
                                            participate_json = participate_response.json()
                                            logging.info(f"Розыгрыш #{idx} ({giveaway_id}): Участие зарегистрировано. Ответ: {participate_json}")
                                        except json.JSONDecodeError:
                                            logging.info(f"Розыгрыш #{idx} ({giveaway_id}): Участие зарегистрировано, ответ не JSON. Текст: {participate_response.text}")
                                else:
                                    logging.warning(f"Розыгрыш #{idx} ({giveaway_id}): Ошибка участия, код {participate_response.status_code}. Текст: {participate_response.text}")

                            except requests.RequestException as e:
                                logging.error(f"Ошибка запроса join {giveaway_id}: {e}")

                        elif response_json.get("is_already_participating"):
                            logging.info(f"Розыгрыш #{idx} ({giveaway_id}): Уже участвует")
                        else:
                            logging.warning(f"Розыгрыш #{idx} ({giveaway_id}): Участие невозможно. Ответ: {response_json}")

                    except json.JSONDecodeError:
                        logging.warning(f"Розыгрыш #{idx} ({giveaway_id}): Ответ requirements не JSON. Текст: {response.text}")
                else:
                    logging.warning(f"Розыгрыш #{idx} ({giveaway_id}): requirements код {response.status_code}. Текст: {response.text}")
            except requests.RequestException as e:
                logging.error(f"Ошибка запроса requirements {giveaway_id}: {e}")

            logging.info("Ожидание 5 секунд перед следующим розыгрышем...")
            await asyncio.sleep(5)

    logging.info("Обработка завершена")


if __name__ == "__main__":
    asyncio.run(main())