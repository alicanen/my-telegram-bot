from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CallbackQueryHandler, ContextTypes
import random


AI_FACTS = [
    "🤖 ChatGPT была обучена на текстах до апреля 2023 года",
    "🧠 Нейронн��е сети вдохновлены устройством мозга",
    "📚 Трансформеры революционизировали ИИ в 2017 году",
    "🎓 Deep Learning требует огромные вычислительные ресурсы",
    "🔬 ИИ используется в медицине для диагностики болезней",
]

AI_TOOLS = [
    "🤖 ChatGPT - генерация текста",
    "🎨 DALL-E - создание изображений",
    "🎵 Jukebox - генерация музыки",
    "💻 TensorFlow - фреймворк машинного обучения",
    "🐍 PyTorch - ещё один популярный фреймворк",
]


async def handle_ai_courses(query, context):
    """Handle AI courses request."""
    courses_text = """
📚 **Рекомендуемые курсы по ИИ:**

🎓 Coursera - Andrew Ng Machine Learning
🎓 Fast.ai - Практическое глубокое обучение
🎓 MIT OpenCourseWare - Введение в ИИ
🎓 Udacity - Nanodegree в ИИ
🎓 DataCamp - Python для Data Science

✨ Начните с основ Python и математики!
    """
    keyboard = [
        [InlineKeyboardButton("💡 Советы", callback_data='ai_tips')],
        [InlineKeyboardButton("🔍 Исследования", callback_data='ai_research')],
        [InlineKeyboardButton("↩️ Назад", callback_data='ai')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(courses_text, reply_markup=reply_markup, parse_mode='Markdown')


async def handle_ai_research(query, context):
    """Handle AI research request."""
    fact = random.choice(AI_FACTS)
    keyboard = [
        [InlineKeyboardButton("🔍 Ещё факт", callback_data='ai_research')],
        [InlineKeyboardButton("🛠️ Инструменты", callback_data='ai_tools')],
        [InlineKeyboardButton("↩️ Назад", callback_data='ai')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        f"🔬 **Интересный факт об ИИ:**\n\n{fact}",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


async def handle_ai_tips(query, context):
    """Handle AI tips request."""
    tips_text = """
💡 **Советы для изучения ИИ:**

1. 📖 Начните с теории и математики
2. 💻 Практикуйтесь на реальных проектах
3. 📚 Читайте исследовательские статьи
4. 🤝 Присоединитесь к сообществу
5. 🏵️ Выберите специализацию (NLP, CV, RL)
6. 🚀 Делайте портфолио своих проектов
7. 🔄 Постоянно обучайтесь новым технологиям
    """
    keyboard = [
        [InlineKeyboardButton("📚 Курсы", callback_data='ai_courses')],
        [InlineKeyboardButton("↩️ Назад", callback_data='ai')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(tips_text, reply_markup=reply_markup, parse_mode='Markdown')


async def handle_ai_tools(query, context):
    """Handle AI tools request."""
    tool = random.choice(AI_TOOLS)
    keyboard = [
        [InlineKeyboardButton("🛠️ Ещё инструмент", callback_data='ai_tools')],
        [InlineKeyboardButton("📚 Курсы", callback_data='ai_courses')],
        [InlineKeyboardButton("↩️ Назад", callback_data='ai')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        f"🛠️ **Популярные инструменты ИИ:**\n\n{tool}",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


def setup_ai_handlers(application: Application) -> None:
    """Setup AI-related handlers."""
    application.add_handler(CallbackQueryHandler(handle_ai_courses, pattern='ai_courses'))
    application.add_handler(CallbackQueryHandler(handle_ai_research, pattern='ai_research'))
    application.add_handler(CallbackQueryHandler(handle_ai_tips, pattern='ai_tips'))
    application.add_handler(CallbackQueryHandler(handle_ai_tools, pattern='ai_tools'))
