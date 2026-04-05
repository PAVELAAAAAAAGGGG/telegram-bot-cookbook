import asyncio
import logging
import os
from datetime import datetime, timedelta

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, Router
from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
logging.basicConfig(level=logging.INFO)

router = Router()
scheduler = AsyncIOScheduler()

bot: Bot = None


# ─── Scheduled job functions ──────────────────────────────────────────────────

async def send_reminder(chat_id: int, text: str):
    await bot.send_message(chat_id, f"⏰ Reminder: {text}")


async def daily_broadcast(chat_id: int):
    now = datetime.now().strftime("%H:%M")
    await bot.send_message(chat_id, f"🌅 Good morning! It's {now}. Have a great day!")


# ─── Handlers ─────────────────────────────────────────────────────────────────

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "⏰ <b>Scheduling examples</b>\n\n"
        "/remind — set a reminder in 10 seconds\n"
        "/daily — subscribe to daily 09:00 message\n"
        "/stop — stop daily messages",
        parse_mode="HTML",
    )


@router.message(Command("remind"))
async def cmd_remind(message: Message):
    chat_id = message.chat.id
    run_at = datetime.now() + timedelta(seconds=10)
    scheduler.add_job(
        send_reminder,
        trigger="date",
        run_date=run_at,
        args=[chat_id, "This is your scheduled reminder!"],
        id=f"remind_{chat_id}",
        replace_existing=True,
    )
    await message.answer("✅ Reminder set! You'll get a message in 10 seconds.")


@router.message(Command("daily"))
async def cmd_daily(message: Message):
    chat_id = message.chat.id
    scheduler.add_job(
        daily_broadcast,
        trigger=CronTrigger(hour=9, minute=0),
        args=[chat_id],
        id=f"daily_{chat_id}",
        replace_existing=True,
    )
    await message.answer("✅ Daily message enabled! You'll get a message every day at 09:00.")


@router.message(Command("stop"))
async def cmd_stop(message: Message):
    chat_id = message.chat.id
    job_id = f"daily_{chat_id}"
    if scheduler.get_job(job_id):
        scheduler.remove_job(job_id)
        await message.answer("🛑 Daily messages stopped.")
    else:
        await message.answer("No active daily job found.")


# ─── Main ─────────────────────────────────────────────────────────────────────

async def main():
    global bot
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    scheduler.start()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
