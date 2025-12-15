# chatbot/telegram_bot.py

from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from django.conf import settings
import asyncio
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Variable global para mantener la aplicación
app = None

# Comando /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('😈¡Hola! Soy tu bot Samuel de Telegram. ¿En qué puedo ayudarte?')

# Comando /help
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('Envíame un mensaje y te responderé.')

# Responde a los mensajes de texto
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(update.message.text)

def get_app():
    """Retorna la instancia única de la aplicación"""
    global app
    if app is None:
        app = Application.builder().token(settings.TELEGRAM_TOKEN).build()
        
        # Registra los comandos
        app.add_handler(CommandHandler("start", start))
        app.add_handler(CommandHandler("help", help_command))
        
        # Registra el manejador de mensajes de texto
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
        
    return app

async def main():
    """Inicia el bot"""
    application = get_app()
    await application.initialize()
    await application.start()
    await application.updater.start_polling()
    
def start_bot():
    """Inicia el bot en un loop asyncio"""
    try:
        asyncio.run(main())
    except Exception as e:
        logger.error(f"Error al iniciar el bot: {e}")
