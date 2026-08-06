from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CallbackQueryHandler, ContextTypes
import random


ARSENAL_NEWS = [
    "🔴 Арсенал объявил о подписании нового защитника!",
    "⚽ Матч Арсенал vs Манчестер Сити в эту субботу",
    "🏆 Арсенал лидирует в таблице Премьер-лиги!",
    "📰 Интервью с главным тренером Артетой",
    "💪 Сакова в отличной форме этого сезона",
]

ARSENAL_PLAYERS = [
    "🔴 Бухаро - лучший нападающий",
    "🛡️ Салиба - надёжный защитник",
    "🏃 Сака - крайний полузащитник",
    "⚡ Мартинелли - скоростной экстремум",
    "🧠 Одегард - творческий полузащитник",
]


async def handle_arsenal_news(query, context):
    """Handle Arsenal news request."""
    news = random.choice(ARSENAL_NEWS)
    keyboard = [
        [InlineKeyboardButton("📰 Ещё новость", callback_data='arsenal_news')],
        [InlineKeyboardButton("👥 Игроки", callback_data='arsenal_players')],
        [InlineKeyboardButton("↩️ Назад", callback_data='arsenal')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        f"⚽ **Последние новости Арсенала:**\n\n{news}",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


async def handle_arsenal_players(query, context):
    """Handle Arsenal players request."""
    player = random.choice(ARSENAL_PLAYERS)
    keyboard = [
        [InlineKeyboardButton("👥 Ещё игрок", callback_data='arsenal_players')],
        [InlineKeyboardButton("📰 Новости", callback_data='arsenal_news')],
        [InlineKeyboardButton("↩️ Назад", callback_data='arsenal')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        f"⚽ **Игроки Арсенала:**\n\n{player}",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


async def handle_arsenal_table(query, context):
    """Handle Arsenal table request."""
    table_text = """
🏆 **Топ 5 Премьер-лиги:**

1. 🔴 Арсенал - 86 очков
2. 🔵 Манчестер Сити - 84 очка
3. ⚪ Тоттенхэм - 80 очков
4. 🔴 Ливерпуль - 78 очков
5. 🔴 Манчестер Юнайтед - 75 очков
    """
    keyboard = [
        [InlineKeyboardButton("↩️ Назад", callback_data='arsenal')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(table_text, reply_markup=reply_markup, parse_mode='Markdown')


async def handle_arsenal_videos(query, context):
    """Handle Arsenal videos request."""
    video_text = """
📹 **Видео Арсенала:**

📹 Лучшие голы сезона
📹 Интервью с игроками
📹 За кулисами тренировок
📹 Анализ матчей

Перейдите на YouTube канал Арсенала для полного контента!
    """
    keyboard = [
        [InlineKeyboardButton("↩️ Назад", callback_data='arsenal')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(video_text, reply_markup=reply_markup, parse_mode='Markdown')


def setup_arsenal_handlers(application: Application) -> None:
    """Setup Arsenal-related handlers."""
    application.add_handler(CallbackQueryHandler(handle_arsenal_news, pattern='arsenal_news'))
    application.add_handler(CallbackQueryHandler(handle_arsenal_players, pattern='arsenal_players'))
    application.add_handler(CallbackQueryHandler(handle_arsenal_table, pattern='arsenal_table'))
    application.add_handler(CallbackQueryHandler(handle_arsenal_videos, pattern='arsenal_videos'))
