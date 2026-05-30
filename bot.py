import logging
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

# Load environment variables from .env file
load_dotenv()

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Define the echo handler
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Echo the user message."""
    if update.message and update.message.text:
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=update.message.text
        )

if __name__ == '__main__':
    # Retrieve the token from environment variables
    token = os.getenv('TELEGRAM_BOT_TOKEN')

    if not token:
        print("Error: TELEGRAM_BOT_TOKEN not found in environment. Please check your .env file.")
        exit(1)

    # Build the application
    application = ApplicationBuilder().token(token).build()

    # Add the echo handler
    echo_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), echo)
    application.add_handler(echo_handler)

    print("Bot is starting...")
    # Run the bot
    application.run_polling()
