import asyncio
import logging
import os
import time
from typing import Any, Awaitable, Callable, Dict

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, Router, BaseMiddleware
from aiogram.types import Message, TelegramObject
from aiogram.filters import CommandStart

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
logging.basicConfig(level=logging.INFO)

router = Router()


# ─── Anti-Spam Middleware ────────────────────────────────────────────────────

class AntiSpamMiddleware(BaseMiddleware):
    def __init__(self, rate: float = 1.5):
        self.rate = rate
        self._last_seen: Dict[int, float] = {}

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any],
    ) -> Any:
        user_id = event.from_user.id
        now = time.monotonic()
        last = self._last_seen.get(user_id, 0)
        if now - last < self.rate:
            await event.answer("⚠️ Slow down! Please wait a moment.")
            return
        self._last_seen[user_id] = now
        return await handler(event, data)


# ─── Logging Middleware ──────────────────────────────────────────────────────

class LoggingMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any],
    ) -> Any:
        user = event.from_user
        logging.info(
            f"[MSG] user_id={user.id} username=@{user.username} text={event.text!r}"
        )
        return await handler(event, data)


# ─── Auth Middleware ─────────────────────────────────────────────────────────

ALLOWED_IDS = [123456789]  # Replace with your user IDs


class AuthMiddleware(BaseMiddleware):
    def __init__(self, allowed_ids: list[int]):
        self.allowed_ids = allowed_ids

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any],
    ) -> Any:
        if event.from_user.id not in self.allowed_ids:
            await event.answer("🚫 Access denied.")
            return
        return await handler(event, data)


# ─── Handlers ────────────────────────────────────────────────────────────────

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("✅ You passed all middlewares! Bot is running.")


@router.message()
async def echo(message: Message):
    await message.answer(f"Echo: {message.text}")


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.message.middleware(AntiSpamMiddleware(rate=1.5))
    dp.message.middleware(LoggingMiddleware())
    # dp.message.middleware(AuthMiddleware(allowed_ids=ALLOWED_IDS))  # uncomment to enable

    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
