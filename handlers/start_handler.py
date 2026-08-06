from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from config import INTERESTS


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    welcome_text = f"""
👋 Привет, {user.first_name}!

Я - бот, созданный специально для вас! 
Я помогу вам получать информацию о:

⚽ ФК Арсенал (Лондон)
🤖 Искусственный Интеллект
🌍 Иностранные языки
😂 Мемы и смешные видео
🍃 Кальян и закуски
🏆 Спорт и соревнования
🎮 Mobile Legends

Используйте /help для списка команд
    """
    
    keyboard = [
        [InlineKeyboardButton("⚽ Арсенал", callback_data='arsenal')],
        [InlineKeyboardButton("🤖 Про ИИ", callback_data='ai')],
        [InlineKeyboardButton("😂 Мемы", callback_data='memes')],
        [InlineKeyboardButton("🎮 Mobile Legends", callback_data='mobile_legends')],
        [InlineKeyboardButton("📚 Справка", callback_data='help')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)
