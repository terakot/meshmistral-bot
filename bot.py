import asyncio
import logging
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from mistralai import Mistral  # ← Официальный SDK

# Загружаем .env
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")

# ТВОЙ АГЕНТ ID
AGENT_ID = "ag_019b8a5413347429bfe5b32608d4f49f"

if not TELEGRAM_TOKEN or not MISTRAL_API_KEY:
    raise ValueError("🚨 Добавь TELEGRAM_TOKEN и MISTRAL_API_KEY!")

# Инициализация
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()
client = Mistral(api_key=MISTRAL_API_KEY)
logging.basicConfig(level=logging.INFO)

async def get_agent_response(prompt: str) -> str:
    """Запрос к ТВОЕМУ АГЕНТУ"""
    try:
        response = client.beta.conversations.start(
            agent_id=AGENT_ID,
            inputs=prompt
        )
        # Извлекаем ответ агента
        return response.messages[-1].content if response.messages else "Нет ответа"
    except Exception as e:
        return f"Ошибка агента: {str(e)}"

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("👋 Привет! Мой персональный агент готов отвечать.")

@dp.message()
async def message_handler(message: types.Message):
    await message.answer("🤔 Мой агент думает...")
    
    response = await get_agent_response(message.text)
    await message.answer(response)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
