import asyncio
import os
import logging
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv
import openai

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

logging.basicConfig(level=logging.INFO)

openai.api_key = OPENAI_API_KEY

dispatcher = Dispatcher()

# Memory storage per user
user_memory = {}


@dispatcher.message(Command("start"))
async def start_handler(message: Message):
    user_id = message.from_user.id
    user_memory[user_id] = []  # reset conversation
    await message.answer("Hello! I'm your AI assistant. Ask me anything.")


@dispatcher.message(Command("help"))
async def help_handler(message: Message):
    help_command = """
Hi there! I'm your AI Telegram bot.

Commands:
/start - start a new conversation
/clear - clear conversation memory
/help - show help menu
"""
    await message.reply(help_command)


@dispatcher.message(Command("clear"))
async def clear_handler(message: Message):
    user_id = message.from_user.id
    user_memory[user_id] = []
    await message.reply("Conversation memory cleared.")


@dispatcher.message()
async def chatgpt_handler(message: Message):
    user_id = message.from_user.id
    user_text = message.text

    # initialize memory if user not present
    if user_id not in user_memory:
        user_memory[user_id] = []

    user_memory[user_id].append(
        {"role": "user", "content": user_text}
    )

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=user_memory[user_id]
        )

        reply = response.choices[0].message.content

        # save assistant response
        user_memory[user_id].append(
            {"role": "assistant", "content": reply}
        )

        await message.answer(reply)

    except Exception as e:
        await message.answer("Error contacting AI.")
        print(e)


async def main():
    bot = Bot(token=TELEGRAM_BOT_TOKEN)

    # skip messages received while bot was offline
    # await bot.delete_webhook(drop_pending_updates=True)

    await dispatcher.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())