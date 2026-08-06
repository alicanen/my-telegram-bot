from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CallbackQueryHandler, ContextTypes


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle button presses."""
    query = update.callback_query
    await query.answer()
    
    callbacks = {
        'arsenal': handle_arsenal_button,
        'ai': handle_ai_button,
        'memes': handle_memes_button,
        'mobile_legends': handle_ml_button,
        'help': handle_help_button,
    }
    
    handler = callbacks.get(query.data)
    if handler:
        await handler(query, context)
    else:
        await query.edit_message_text(f"Выбран: {query.data}")


async def handle_arsenal_button(query, context):
    """Handle Arsenal button."""
    text = "⚽ **ФК Арсенал**\n\nПолучите последние новости о клубе из Лондона!"
    keyboard = [
        [InlineKeyboardButton("📰 Свежие новости", callback_data='arsenal_news')],
        [InlineKeyboardButton("📊 Таблица лиги", callback_data='arsenal_table')],
        [InlineKeyboardButton("📹 Видео матчей", callback_data='arsenal_videos')],
        [InlineKeyboardButton("↩️ Назад", callback_data='back')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')


async def handle_ai_button(query, context):
    """Handle AI button."""
    text = "🤖 **Искусственный Интеллект**\n\nЭкспертная информация об ИИ и машинном обучении!"
    keyboard = [
        [InlineKeyboardButton("📚 Курсы и ресурсы", callback_data='ai_courses')],
        [InlineKeyboardButton("🔍 Исследования", callback_data='ai_research')],
        [InlineKeyboardButton("💡 Советы", callback_data='ai_tips')],
        [InlineKeyboardButton("↩️ Назад", callback_data='back')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')


async def handle_memes_button(query, context):
    """Handle Memes button."""
    text = "😂 **Мемы**\n\nСмешные картинки и видео каждый день!"
    keyboard = [
        [InlineKeyboardButton("🎲 Случайный мем", callback_data='meme_random')],
        [InlineKeyboardButton("🔥 Топ мемов", callback_data='meme_top')],
        [InlineKeyboardButton("🎮 Мемы про игры", callback_data='meme_gaming')],
        [InlineKeyboardButton("↩️ Назад", callback_data='back')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')


async def handle_ml_button(query, context):
    """Handle Mobile Legends button."""
    text = "🎮 **Mobile Legends: Bang Bang**\n\nЛучший мобильный MOBA!"
    keyboard = [
        [InlineKeyboardButton("🏆 Турниры", callback_data='ml_tournaments')],
        [InlineKeyboardButton("👥 Персонажи", callback_data='ml_heroes')],
        [InlineKeyboardButton("📊 Мета", callback_data='ml_meta')],
        [InlineKeyboardButton("↩️ Назад", callback_data='back')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')


async def handle_help_button(query, context):
    """Handle Help button."""
    help_text = "📋 Используйте /help для полного списка команд"
    await query.edit_message_text(help_text)


async def handle_back(query, context):
    """Handle back button."""
    keyboard = [
        [InlineKeyboardButton("⚽ Арсенал", callback_data='arsenal')],
        [InlineKeyboardButton("🤖 Про ИИ", callback_data='ai')],
        [InlineKeyboardButton("😂 Мемы", callback_data='memes')],
        [InlineKeyboardButton("🎮 Mobile Legends", callback_data='mobile_legends')],
        [InlineKeyboardButton("📚 Справка", callback_data='help')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        "👋 Выберите интересующую вас категорию:",
        reply_markup=reply_markup
    )


def setup_interests_handlers(application: Application) -> None:
    """Setup all interest-related handlers."""
    application.add_handler(CallbackQueryHandler(handle_back, pattern='back'))
    application.add_handler(CallbackQueryHandler(button_callback))
