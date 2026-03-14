# Telegram AI Chatbot

A simple AI-powered Telegram chatbot built with Python.
The bot uses the Telegram Bot API and OpenAI's GPT model to generate responses and maintains conversation memory per user.

## Features

* AI-powered responses using OpenAI
* Telegram bot built with aiogram
* Per-user conversation memory
* Commands for starting, clearing, and getting help
* Asynchronous architecture using asyncio

## Technologies Used

* Python 3
* Aiogram
* OpenAI API
* python-dotenv

## Project Structure

```
telegram_chatbot/
│
├── main.py
├── .env
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```
git clone https://github.com/yourusername/telegram-ai-bot.git
cd telegram-ai-bot
```

### 2. Create a virtual environment

```
python -m venv venv
```

Activate it:

Mac/Linux

```
source venv/bin/activate
```

Windows

```
venv\Scripts\activate
```

### 3. Install dependencies

```
pip install aiogram openai python-dotenv
```

## Environment Variables

Create a `.env` file in the root directory.

```
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
OPENAI_API_KEY=your_openai_api_key
```

### Getting the Tokens

Telegram Bot Token
Create a bot using BotFather in Telegram.

OpenAI API Key
Create an API key from your OpenAI dashboard.

## Running the Bot

Start the bot with:

```
python main.py
```

If successful, the terminal will display:

```
INFO:aiogram.dispatcher:Start polling
```

## Bot Commands

| Command | Description               |
| ------- | ------------------------- |
| /start  | Start a new conversation  |
| /help   | Show help menu            |
| /clear  | Clear conversation memory |

## How Conversation Memory Works

Each user has their own conversation history stored in memory using a Python dictionary.

Example structure:

```
user_memory = {
  123456: [
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hi! How can I help?"}
  ]
}
```

This allows the bot to maintain context during a conversation.

Note: Memory resets when the bot restarts.

## Future Improvements

* Persistent storage using Redis or PostgreSQL
* Streaming responses
* Rate limiting
* Docker deployment
* Webhook support for production

## License

MIT License
