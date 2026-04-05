import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.filters import CommandStart, Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

router = Router()


class Registration(StatesGroup):
    name = State()
    age = State()
    email = State()


cancel_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="❌ Cancel")]],
    resize_keyboard=True,
)


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.set_state(Registration.name)
    await message.answer(
        "👋 Welcome! Let's register.\n\nEnter your <b>name</b>:",
        reply_markup=cancel_kb,
        parse_mode="HTML",
    )


@router.message(F.text == "❌ Cancel")
async def cancel_handler(message: Message, state: FSMContext):
    current = await state.get_state()
    if current is None:
        await message.answer("Nothing to cancel.", reply_markup=ReplyKeyboardRemove())
        return
    await state.clear()
    await message.answer("❌ Registration cancelled.", reply_markup=ReplyKeyboardRemove())


@router.message(Registration.name)
async def process_name(message: Message, state: FSMContext):
    name = message.text.strip()
    if len(name) < 2:
        await message.answer("Name is too short. Please enter a valid name:")
        return
    await state.update_data(name=name)
    await state.set_state(Registration.age)
    await message.answer(f"Nice to meet you, <b>{name}</b>!\n\nNow enter your <b>age</b>:", parse_mode="HTML")


@router.message(Registration.age)
async def process_age(message: Message, state: FSMContext):
    if not message.text.isdigit() or not (1 <= int(message.text) <= 120):
        await message.answer("Please enter a valid age (1–120):")
        return
    await state.update_data(age=int(message.text))
    await state.set_state(Registration.email)
    await message.answer("Enter your <b>email</b>:", parse_mode="HTML")


@router.message(Registration.email)
async def process_email(message: Message, state: FSMContext):
    email = message.text.strip()
    if "@" not in email or "." not in email:
        await message.answer("Please enter a valid email address:")
        return
    await state.update_data(email=email)
    data = await state.get_data()
    await state.clear()
    await message.answer(
        f"✅ <b>Registration complete!</b>\n\n"
        f"👤 Name: {data['name']}\n"
        f"🎂 Age: {data['age']}\n"
        f"📧 Email: {data['email']}",
        reply_markup=ReplyKeyboardRemove(),
        parse_mode="HTML",
    )


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
