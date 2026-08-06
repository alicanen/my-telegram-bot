import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Bot Configuration
BOT_TOKEN = os.getenv('BOT_TOKEN')
if not BOT_TOKEN:
    raise ValueError('BOT_TOKEN not found in .env file')

# API Keys
NEWS_API_KEY = os.getenv('NEWS_API_KEY', '')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')

# Database
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///bot_database.db')

# Bot Settings
DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'

# Interests
INTERESTS = {
    'arsenal': '⚽ ФК Арсенал (Лондон)',
    'ai': '🤖 Искусственный Интеллект',
    'languages': '🌍 Иностранные языки',
    'memes': '😂 Мемы',
    'hookah': '🍃 Кальян',
    'sports': '🏆 Спорт',
    'mobile_legends': '🎮 Mobile Legends'
}
