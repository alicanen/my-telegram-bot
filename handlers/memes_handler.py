from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CallbackQueryHandler, ContextTypes
import random


MEMES = [
    "😂 Когда срок сдачи завтра, а код не написан",
    "😂 Разработчик VS Дизайнер в одном проекте",
    "😂 Мой код в production vs мой код дома",
    "😂 Когда баг появился после одной строки кода",
    "😂 Stack Overflow спасает жизни разработчиков",
    "😂 Понедельник разработчика: npm install",
    "😂 Комментарий: // Хорошо это работает, но я не знаю почему",
]

GAMING_MEMES = [
    "🎮 Когда видишь чита в Mobile Legends",
    "🎮 Когда тиммейт афк в начале матча",
    "🎮 Тиммейт пикает поддержку и идёт фармить",
    "🎮 Спам эмодзи после победы",
    "🎮 Выбор персонажа за 0.1 секунды до старта",
]


async def handle_meme_random(query, context):
    """Handle random meme request."""
    meme = random.choice(MEMES)
    keyboard = [
        [InlineKeyboardButton("🎲 Ещё мем", callback_data='meme_random')],
        [InlineKeyboardButton("🔥 Топ мемов", callback_data='meme_top')],
        [InlineKeyboardButton("🎮 Мемы про игры", callback_data='meme_gaming')],
        [InlineKeyboardButton("↩️ Назад", callback_data='memes')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        f"😂 **Случайный мем:**\n\n{meme}",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


async def handle_meme_top(query, context):
    """Handle top memes request."""
    top_text = """
🔥 **Топ мемов на этой неделе:**

1️⃣ Баги в production коде 😭
2️⃣ Git merge конфликты 💥
3️⃣ Забытый console.log() 🤦
4️⃣ Кофе разработчика ☕
5️⃣ Дедлайн приближается ⏰

💬 Поделитесь своим самым смешным мемом!
    """
    keyboard = [
        [InlineKeyboardButton("🎲 Случайный мем", callback_data='meme_random')],
        [InlineKeyboardButton("↩️ Назад", callback_data='memes')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(top_text, reply_markup=reply_markup, parse_mode='Markdown')


async def handle_meme_gaming(query, context):
    """Handle gaming memes request."""
    gaming_meme = random.choice(GAMING_MEMES)
    keyboard = [
        [InlineKeyboardButton("🎮 Ещё мем про игры", callback_data='meme_gaming')],
        [InlineKeyboardButton("🎲 Случайный мем", callback_data='meme_random')],
        [InlineKeyboardButton("↩️ Назад", callback_data='memes')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        f"🎮 **Мем про игры:**\n\n{gaming_meme}",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


def setup_memes_handlers(application: Application) -> None:
    """Setup memes-related handlers."""
    application.add_handler(CallbackQueryHandler(handle_meme_random, pattern='meme_random'))
    application.add_handler(CallbackQueryHandler(handle_meme_top, pattern='meme_top'))
    application.add_handler(CallbackQueryHandler(handle_meme_gaming, pattern='meme_gaming'))
