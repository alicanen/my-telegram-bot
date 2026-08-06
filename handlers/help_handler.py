from telegram import Update
from telegram.ext import ContextTypes


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    help_text = """
📋 **Список доступных команд:**

/start - Начало работы с ботом
/help - Показать эту справку
/arsenal - Новости ФК Арсенал
/ai - Информация об ИИ
/memes - Случайные мемы
/ml - Информация о Mobile Legends
/stats - Ваша статистика
/settings - Настройки бота

**Функции:**
- 🔔 Подписка на уведомления
- 💬 Общение на английском/других языках
- 📊 Статистика мастеров Mobile Legends
- 🏵️ Советы по игровым стратегиям

**Вопросы?** Напишите /support
    """
    
    await update.message.reply_text(help_text, parse_mode='Markdown')
