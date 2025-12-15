from django.core.management.base import BaseCommand
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)
from django.conf import settings


class Command(BaseCommand):
    help = "Bot Telegram con menú, chat y comandos"

    def handle(self, *args, **kwargs):
        app = ApplicationBuilder().token(settings.TELEGRAM_TOKEN).build()

        # ================== /START ==================
        async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
            keyboard = [
                [InlineKeyboardButton("🤖 Chat Pregunton", callback_data="chat")],
                [InlineKeyboardButton("💻 Comandos de Computación", callback_data="cmds")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)

            await update.message.reply_text(
                "Hola 👋\n"
                "Soy Tu bot SAMU 🤖\n\n"
                "Elige una opción:",
                reply_markup=reply_markup
            )

        # ================== BOTONES ==================
        async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
            query = update.callback_query
            await query.answer()

            if query.data == "chat":
                context.user_data["mode"] = "chatgpt"
                await query.message.reply_text(
                    "🤖 Modo IA activado\n"
                    "Escribe cualquier pregunta sobre computación o software de clase de malaver."
                )

            elif query.data == "cmds":
                context.user_data["mode"] = None
                await query.message.reply_text(
                    " Comandos disponibles:\n"
                    "/python\n"
                    "/django\n"
                    "/api\n"
                    "/linux\n"
                    "/git"
                )

        # ================== CHAT TIPO CHATGPT ==================
        async def chatgpt(update: Update, context: ContextTypes.DEFAULT_TYPE):
            if context.user_data.get("mode") != "chatgpt":
                return

            texto = update.message.text.lower()

            respuestas = {
                "api": " Una API REST permite que sistemas se comuniquen usando HTTP (GET, POST, PUT, DELETE).",
                "django": " Django es un framework web en Python, rápido, seguro y escalable.",
                "python": " Python es un lenguaje sencillo y poderoso usado en IA, web y automatización.",
                "linux": " Linux es un sistema operativo libre usado en servidores.",
                "git": " Git es un sistema de control de versiones para trabajar en equipo.",
            }

            for clave, respuesta in respuestas.items():
                if clave in texto:
                    await update.message.reply_text(respuesta)
                    return

            await update.message.reply_text(
                " Buena pregunta!!\n"
                "Sé responder sobre:\n"
                "- Python\n"
                "- Django\n"
                "- APIs REST\n"
                "- Linux\n"
                "- Git\n\n"
                "Prueba preguntando por alguno 😉"
            )

        # ================== COMANDOS ==================
        async def python_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
            await update.message.reply_text(
                " Python:\nLenguaje fácil, potente y muy usado en programación moderna."
            )

        async def django_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
            await update.message.reply_text(
                " Django:\nFramework web en Python que sigue el patrón MVC (MTV)."
            )

        async def api_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
            await update.message.reply_text(
                " API REST:\nArquitectura para comunicar aplicaciones vía HTTP."
            )

        async def linux_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
            await update.message.reply_text(
                " Linux:\nSistema operativo libre, rápido y seguro."
            )

        async def git_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
            await update.message.reply_text(
                "🔧 Git:\nPermite guardar versiones del código y trabajar en equipo."
            )

        # ================== HANDLERS ==================
        app.add_handler(CommandHandler("start", start))
        app.add_handler(CallbackQueryHandler(buttons))

        app.add_handler(CommandHandler("python", python_cmd))
        app.add_handler(CommandHandler("django", django_cmd))
        app.add_handler(CommandHandler("api", api_cmd))
        app.add_handler(CommandHandler("linux", linux_cmd))
        app.add_handler(CommandHandler("git", git_cmd))

        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chatgpt))

        print("🤖 Bot corriendo correctamente...")
        app.run_polling()
