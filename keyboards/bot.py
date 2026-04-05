import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import (
    Message, CallbackQuery,
    ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove,
    InlineKeyboardMarkup, InlineKeyboardButton,
)
from aiogram.filters import Command, CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

router = Router()

FRUITS = ["🍎 Apple", "🍌 Banana", "🍇 Grapes", "🍊 Orange", "🍓 Strawberry", "🍋 Lemon"]


# ─── Reply Keyboard ───────────────────────────────────────────────────────────

def reply_keyboard() -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    builder.button(text="📋 List")
    builder.button(text="⚙️ Settings")
    builder.button(text="ℹ️ About")
    builder.button(text="📞 Contact")
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "👋 Hello! Use the commands below:\n"
        "/reply — Reply keyboard\n"
        "/inline — Inline keyboard\n"
        "/dynamic — Dynamic keyboard\n"
        "/remove — Remove keyboard",
    )


@router.message(Command("reply"))
async def cmd_reply(message: Message):
    await message.answer("Here's a Reply keyboard:", reply_markup=reply_keyboard())


@router.message(Command("remove"))
async def cmd_remove(message: Message):
    await message.answer("Keyboard removed.", reply_markup=ReplyKeyboardRemove())


# ─── Inline Keyboard ──────────────────────────────────────────────────────────

def inline_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="✅ Confirm", callback_data="action:confirm")
    builder.button(text="❌ Cancel", callback_data="action:cancel")
    builder.button(text="🌐 Website", url="https://github.com/stonexy/telegram-bot-cookbook")
    builder.adjust(2, 1)
    return builder.as_markup()


@router.message(Command("inline"))
async def cmd_inline(message: Message):
    await message.answer("Here's an Inline keyboard:", reply_markup=inline_keyboard())


@router.callback_query(F.data.startswith("action:"))
async def handle_action(callback: CallbackQuery):
    action = callback.data.split(":")[1]
    responses = {"confirm": "✅ Confirmed!", "cancel": "❌ Cancelled!"}
    await callback.answer(responses.get(action, "Unknown action"))
    await callback.message.edit_text(responses.get(action, "Done"))


# ─── Dynamic Keyboard ─────────────────────────────────────────────────────────

def dynamic_keyboard(items: list[str]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for item in items:
        builder.button(text=item, callback_data=f"pick:{item}")
    builder.adjust(2)
    return builder.as_markup()


@router.message(Command("dynamic"))
async def cmd_dynamic(message: Message):
    await message.answer("Pick a fruit:", reply_markup=dynamic_keyboard(FRUITS))


@router.callback_query(F.data.startswith("pick:"))
async def handle_pick(callback: CallbackQuery):
    item = callback.data.split(":", 1)[1]
    await callback.answer(f"You picked {item}!")
    await callback.message.edit_text(f"You picked: {item}")


# ─── Reply button handlers ────────────────────────────────────────────────────

@router.message(F.text == "📋 List")
async def handle_list(message: Message):
    await message.answer("📋 Here's your list!")

@router.message(F.text == "⚙️ Settings")
async def handle_settings(message: Message):
    await message.answer("⚙️ Settings coming soon!")

@router.message(F.text == "ℹ️ About")
async def handle_about(message: Message):
    await message.answer("ℹ️ Telegram Bot Cookbook — keyboard examples.")

@router.message(F.text == "📞 Contact")
async def handle_contact(message: Message):
    await message.answer("📞 Contact: @stonexy")


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
