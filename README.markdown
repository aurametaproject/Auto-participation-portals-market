# Giveaway Parser and Auto-Joiner (English)

A Python-based toolset for parsing and automatically participating in giveaways on the `portals-market.com` platform. The project includes two scripts: one for fetching active giveaways and another for automating participation by joining required Telegram channels and registering in giveaways.

## Features

- **Parser (`bot.py`)**: Retrieves a list of active giveaways from the `portals-market.com` API and saves them to `giveaways.json`.
- **Auto-Joiner (`main.py`)**: Reads giveaways from the JSON file, joins required Telegram channels using Pyrogram, and registers participation via API.
- **Logging**: Comprehensive logging to both console and files (`parser.log` and `userbot.log`) for easy debugging and monitoring.
- **Error Handling**: Manages Telegram flood limits, invalid channels, and API errors gracefully.

## Prerequisites

- **Python**: Version 3.8 or higher
- **Dependencies**:
  - `curl_cffi`: For HTTP requests with browser impersonation
  - `pyrogram`: For Telegram API interactions
  - `portalsmp`: Custom library for interacting with the `portals-market.com` API (ensure availability)
- **Telegram API Credentials**: Obtain `API_ID` and `API_HASH` from [my.telegram.org](https://my.telegram.org).

## Installation

1. **Install Python**: Download and install Python 3.8+ from [python.org](https://www.python.org/downloads/).

2. **Create a Virtual Environment** (recommended):
   ```bash
   python -m venv venv
   ```
   Activate it:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

3. **Install Dependencies**:
   ```bash
   pip install curl_cffi pyrogram
   ```
   *Note*: The `portalsmp` library is assumed to be a custom module. Ensure it is available in your project directory or install it if provided externally.

4. **Configure API Credentials**:
   - Replace `YOUR_API_ID` and `YOUR_API_HASH` in both `bot.py` and `main.py` with your Telegram API credentials.

## Usage

1. **Run the Giveaway Parser**:
   ```bash
   python bot.py
   ```
   - Fetches active giveaways and saves them to `giveaways.json`.
   - Check logs in `parser.log` and the console for details.

2. **Run the Auto-Joiner**:
   ```bash
   python main.py
   ```
   - Reads `giveaways.json`, joins required Telegram channels, and attempts to register in each giveaway.
   - Logs are saved to `userbot.log` and displayed in the console.

## Project Structure

- **`bot.py`**: Fetches and saves active giveaways.
- **`main.py`**: Automates joining Telegram channels and registering in giveaways.
- **`giveaways.json`**: Output file containing parsed giveaway data.
- **`parser.log`**: Log file for the parser script.
- **`userbot.log`**: Log file for the auto-joiner script.

## Error Handling

- **FloodWait**: The script pauses automatically if Telegram imposes rate limits.
- **Channel Errors**: Skips invalid or private channels and logs issues.
- **API Issues**: Logs HTTP errors or invalid responses from the `portals-market.com` API.

## Important Notes

- **Use Responsibly**: Automated participation may violate the terms of service of `portals-market.com` or Telegram, potentially leading to account restrictions or bans.
- **API Credentials**: Keep your `API_ID` and `API_HASH` secure and never share them publicly.
- **Custom Library**: Ensure the `portalsmp` module is correctly set up, as it is critical for API interactions.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for bug reports, feature requests, or improvements.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Disclaimer

This tool is provided for educational purposes only. The author is not responsible for any misuse or consequences arising from its use, including account bans or legal issues.

---

# Парсер и Автоучастие в Розыгрышах (Русский)

Набор инструментов на Python для парсинга и автоматического участия в розыгрышах на платформе `portals-market.com`. Проект включает два скрипта: один для получения списка активных розыгрышей, другой для автоматического участия путем подписки на Telegram-каналы и регистрации в розыгрышах.

## Возможности

- **Парсер (`bot.py`)**: Извлекает список активных розыгрышей через API `portals-market.com` и сохраняет их в `giveaways.json`.
- **Автоучастие (`main.py`)**: Читает данные из JSON, подписывается на требуемые Telegram-каналы с помощью Pyrogram и регистрирует участие через API.
- **Логирование**: Подробное логирование в консоль и файлы (`parser.log` и `userbot.log`) для удобной отладки.
- **Обработка ошибок**: Управляет ограничениями Telegram, недоступными каналами и ошибками API.

## Требования

- **Python**: Версия 3.8 или выше
- **Зависимости**:
  - `curl_cffi`: Для HTTP-запросов с имитацией браузера
  - `pyrogram`: Для работы с Telegram API
  - `portalsmp`: Пользовательская библиотека для взаимодействия с API `portals-market.com` (убедитесь в её наличии)
- **Учетные данные Telegram API**: Получите `API_ID` и `API_HASH` на [my.telegram.org](https://my.telegram.org).

## Установка

1. **Установите Python**: Скачайте и установите Python 3.8+ с [python.org](https://www.python.org/downloads/).

2. **Создайте виртуальное окружение** (рекомендуется):
   ```bash
   python -m venv venv
   ```
   Активируйте его:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

3. **Установите зависимости**:
   ```bash
   pip install curl_cffi pyrogram
   ```
   *Примечание*: Библиотека `portalsmp` предполагается пользовательской. Убедитесь, что она доступна в директории проекта или установлена.

4. **Настройте API-ключи**:
   - Замените `YOUR_API_ID` и `YOUR_API_HASH` в файлах `bot.py` и `main.py` на ваши реальные учетные данные Telegram.

## Использование

1. **Запустите парсер розыгрышей**:
   ```bash
   python bot.py
   ```
   - Извлекает активные розыгрыши и сохраняет их в `giveaways.json`.
   - Логи доступны в `parser.log` и консоли.

2. **Запустите скрипт автоучастия**:
   ```bash
   python main.py
   ```
   - Читает `giveaways.json`, подписывается на Telegram-каналы и регистрирует участие в розыгрышах.
   - Логи сохраняются в `userbot.log` и отображаются в консоли.

## Структура проекта

- **`bot.py`**: Извлекает и сохраняет данные о розыгрышах.
- **`main.py`**: Автоматизирует подписку на каналы и участие в розыгрышах.
- **`giveaways.json`**: Файл с данными о розыгрышах.
- **`parser.log`**: Лог-файл для парсера.
- **`userbot.log`**: Лог-файл для скрипта автоучастия.

## Обработка ошибок

- **FloodWait**: Скрипт автоматически приостанавливается при достижении лимитов Telegram.
- **Ошибки каналов**: Пропускает недоступные или приватные каналы, логируя проблемы.
- **Ошибки API**: Логирует HTTP-ошибки или некорректные ответы от `portals-market.com`.

## Важные замечания

- **Используйте ответственно**: Автоматизация может нарушать правила `portals-market.com` или Telegram, что может привести к блокировке аккаунта.
- **Безопасность API**: Храните `API_ID` и `API_HASH` в секрете и не публикуйте их.
- **Пользовательская библиотека**: Убедитесь, что модуль `portalsmp` настроен корректно, так как он необходим для работы с API.

## Вклад в проект

Приветствуются любые улучшения! Отправляйте pull request или открывайте issue для сообщений об ошибках, запросов функций или предложений.

## Лицензия

Проект распространяется под лицензией MIT. Подробности в файле [LICENSE](LICENSE).

## Отказ от ответственности

Этот инструмент предоставляется только в образовательных целях. Автор не несет ответственности за любое использование или последствия, включая блокировки аккаунтов или юридические проблемы.