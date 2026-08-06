from telegram import Update
from telegram.ext import ContextTypes


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Echo the user message and suggest help."""
    user_message = update.message.text
    
    response = f"""
👋 Я получил ваше сообщение: "{user_message}"

Используйте команды для взаимодействия:
/start - Главное меню
/help - Список всех команд

Или нажмите кнопку "📚 Справка" для быстрого доступа.
    """
    
    await update.message.reply_text(response)
