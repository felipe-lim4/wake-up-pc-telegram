#!/usr/bin/env python

import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from wakeonlan import wake

from config import settings

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)


def restricted(user_id: int) -> bool:
    return str(user_id) == str(settings.ALLOWED_USER)


def wake_pc() -> None:
    """Wake up the PC using Wake-on-LAN."""
    wake(settings.MAC_ADDRESS, host=settings.HOST)


async def _enviar_wake(update: Update) -> None:
    user = update.effective_user
    if not update.message or not user or not restricted(user.id):
        return
    try:
        await update.message.reply_html(
            rf"Eai xará, mandando sinal pro teu PC {user.mention_html()}!"
        )
        wake_pc()
    except Exception as e:
        logger.error(f"Erro ao acordar o PC: {e}")
        await update.message.reply_text(f"Erro ao ligar o PC xará: {e}")
        return

    await update.message.reply_text("⚡ Sinal enviado! Aguardando o PC ligar...")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await _enviar_wake(update)


async def ligar(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await _enviar_wake(update)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    if not update.message or not user or not restricted(user.id):
        return
    await update.message.reply_text("Comandos disponíveis:\n/ligar - Liga o PC\n/start - Liga o PC")


def main() -> None:
    application = Application.builder().token(settings.TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("ligar", ligar))
    application.add_handler(CommandHandler("help", help_command))

    logger.info("Bot iniciado...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()