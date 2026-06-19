import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message

# Вставьте сюда ваш токен от BotFather
TOKEN = "8630574455:AAF9NTi6Fg_lAOYIkilA20n7uzDw0cAKTR8"

dp = Dispatcher()

@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    """
    Обработчик команды /start
    """
    await message.answer(f"Привет, {html.bold(message.from_user.full_name)}! Я простой бот.")

@dp.message()
async def echo_handler(message: Message) -> None:
    """
    Обработчик всех остальных текстовых сообщений (Эхо)
    """
    try:
        # Отправляем обратно то же самое сообщение
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        # Если прислали что-то, что бот не может скопировать (например, стикер)
        await message.answer("Ничего себе! Но я умею повторять только текст.")

async def main() -> None:
    # Инициализируем бота с включенным HTML-форматированием
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    
    # Запускаем процесс получения обновлений (Long Polling)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
