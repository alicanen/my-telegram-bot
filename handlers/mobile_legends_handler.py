from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CallbackQueryHandler, ContextTypes
import random


ML_HEROES = [
    "⚔️ Alucard - Боец с высоким уроном",
    "🏹 Miya - Стрелок с быстрой атакой",
    "🛡️ Tigreal - Танк с хорошим контролем",
    "🔥 Eudora - Маг с электрическими умениями",
    "👻 Hanzo - Убийца с невидимостью",
    "⚡ Lesley - Стрелок с прицелом",
    "🗡️ Saber - Боец с силовыми ударами",
]

ML_TIPS = [
    "💡 Защищайте свою базу - это главное!",
    "💡 Экономьте экономию на ранней игре",
    "💡 Выбор персонажа зависит от команды",
    "💡 Ward placement критичен для победы",
    "💡 Общайтесь с тиммейтом через пинги",
    "💡 Не гоняйте врагов в их базу",
    "💡 Фармите лесом и линиями эффективно",
]

META_INFO = """
📊 **Текущая Мета (Сезон 2026):**

🏆 ТОП герои:
1. Esmeralda - невероятно прочная
2. Phoveus - отличный контроль
3. Claude - мобильный убийца
4. Mathilda - быстрая поддержка

⚡ Рекомендуемый строй:
- Начинайте с булавки
- Защита в основном
- Тогда наносите урон
"""


async def handle_ml_heroes(query, context):
    """Handle Mobile Legends heroes request."""
    hero = random.choice(ML_HEROES)
    keyboard = [
        [InlineKeyboardButton("👥 Ещё герой", callback_data='ml_heroes')],
        [InlineKeyboardButton("📊 Мета", callback_data='ml_meta')],
        [InlineKeyboardButton("💡 Советы", callback_data='ml_tips')],
        [InlineKeyboardButton("↩️ Назад", callback_data='mobile_legends')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        f"🎮 **Персонажи Mobile Legends:**\n\n{hero}",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


async def handle_ml_meta(query, context):
    """Handle Mobile Legends meta request."""
    keyboard = [
        [InlineKeyboardButton("👥 Герои", callback_data='ml_heroes')],
        [InlineKeyboardButton("💡 Советы", callback_data='ml_tips')],
        [InlineKeyboardButton("↩️ Назад", callback_data='mobile_legends')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        META_INFO,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


async def handle_ml_tips(query, context):
    """Handle Mobile Legends tips request."""
    tip = random.choice(ML_TIPS)
    keyboard = [
        [InlineKeyboardButton("💡 Ещё совет", callback_data='ml_tips')],
        [InlineKeyboardButton("👥 Герои", callback_data='ml_heroes')],
        [InlineKeyboardButton("↩️ Назад", callback_data='mobile_legends')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        f"💡 **Совет для победы:**\n\n{tip}",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


async def handle_ml_tournaments(query, context):
    """Handle Mobile Legends tournaments request."""
    tournament_text = """
🏆 **Грядущие турниры:**

🌟 Mobile Legends Championship (MLC)
🌟 Professional League (MPL) - разные регионы
🌟 Всемирный чемпионат (M-World)
🌟 All-Stars - развлекательный турнир

💰 Общий призовой фонд: миллионы долларов!
📺 Трансляции на YouTube и Twitch
    """
    keyboard = [
        [InlineKeyboardButton("👥 Герои", callback_data='ml_heroes')],
        [InlineKeyboardButton("↩️ Назад", callback_data='mobile_legends')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(tournament_text, reply_markup=reply_markup, parse_mode='Markdown')


def setup_ml_handlers(application: Application) -> None:
    """Setup Mobile Legends-related handlers."""
    application.add_handler(CallbackQueryHandler(handle_ml_heroes, pattern='ml_heroes'))
    application.add_handler(CallbackQueryHandler(handle_ml_meta, pattern='ml_meta'))
    application.add_handler(CallbackQueryHandler(handle_ml_tips, pattern='ml_tips'))
    application.add_handler(CallbackQueryHandler(handle_ml_tournaments, pattern='ml_tournaments'))
