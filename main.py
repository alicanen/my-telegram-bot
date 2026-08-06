#!/usr/bin/env python3
"""
Main Telegram Bot Application
Interests: Arsenal, AI, Languages, Memes, Hookah, Sports, Mobile Legends
"""

import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

from config import BOT_TOKEN, INTERESTS
from handlers.start_handler import start
from handlers.help_handler import help_command
from handlers.interests_handler import setup_interests_handlers
from handlers.arsenal_handler import setup_arsenal_handlers
from handlers.ai_handler import setup_ai_handlers
from handlers.memes_handler import setup_memes_handlers
from handlers.mobile_legends_handler import setup_ml_handlers
from handlers.echo_handler import echo

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Log the error and send a telegram message to notify the developer."""
    logger.error(msg="Exception while handling an update:", exc_info=context.error)
    
    if update and update.effective_message:
        await update.effective_message.reply_text(
            "❌ Произошла ошибка. Попробуйте позже или используйте /help"
        )


def main() -> None:
    """Start the bot."""
    # Create the Application
    application = Application.builder().token(BOT_TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    
    # Setup feature handlers
    setup_interests_handlers(application)
    setup_arsenal_handlers(application)
    setup_ai_handlers(application)
    setup_memes_handlers(application)
    setup_ml_handlers(application)
    
    # Echo handler - должен быть в конце
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    
    # Error handler
    application.add_error_handler(error_handler)

    # Run the bot
    logger.info("🚀 Bot started successfully!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
