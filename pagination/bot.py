import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

router = Router()

ITEMS = [f"Item {i}" for i in range(1, 51)]
PAGE_SIZE = 5


def get_page(items: list, page: int, size: int) -> list:
    start = page * size
    return items[start : start + size]


def pagination_keyboard(page: int, total_pages: int) -> InlineKeyboardMarkup:
    buttons = []
    row = []
    if page > 0:
        row.append(InlineKeyboardButton(text="◀ Prev", callback_data=f"page:{page - 1}"))
    row.append(InlineKeyboardButton(text=f"{page + 1}/{total_pages}", callback_data="noop"))
    if page < total_pages - 1:
        row.append(InlineKeyboardButton(text="Next ▶", callback_data=f"page:{page + 1}"))
    buttons.append(row)
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def format_page(items: list, page: int) -> str:
    total_pages = -(-len(ITEMS) // PAGE_SIZE)
    current = get_page(items, page, PAGE_SIZE)
    lines = [f"📋 Page {page + 1} / {total_pages}\n"]
    for item in current:
        lines.append(f"• {item}")
    return "\n".join(lines)


@router.message(CommandStart())
async def cmd_start(message: Message):
    total_pages = -(-len(ITEMS) // PAGE_SIZE)
    text = format_page(ITEMS, 0)
    kb = pagination_keyboard(0, total_pages)
    await message.answer(text, reply_markup=kb)


@router.callback_query(F.data.startswith("page:"))
async def handle_page(callback: CallbackQuery):
    page = int(callback.data.split(":")[1])
    total_pages = -(-len(ITEMS) // PAGE_SIZE)
    text = format_page(ITEMS, page)
    kb = pagination_keyboard(page, total_pages)
    await callback.message.edit_text(text, reply_markup=kb)
    await callback.answer()


@router.callback_query(F.data == "noop")
async def handle_noop(callback: CallbackQuery):
    await callback.answer()


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
