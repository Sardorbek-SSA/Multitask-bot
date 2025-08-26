import logging
import random
import re
import string
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Command
from environs import Env
from googletrans import Translator

logging.basicConfig(level=logging.INFO)

env = Env()
env.read_env()
TOKEN = env.str("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

translator = Translator()

@dp.message(CommandStart())
async def start_command(message: types.Message):
    await message.answer(
        "👋 Salom! Men ko'p funksiyali botman.\n\n"
        "Mening imkoniyatlarim:\n"
        "➕ Kalkulyator (masalan: 2+3)\n"
        "🎲 Random son (/random)\n"
        "🌍 Tarjima (hello → salom)\n"
        "💰 Valyuta (100 usd → 120000 so'm)\n"
        "🔐 Parol generator (/password)"
    )

@dp.message(Command("random"))
async def random_command(message: types.Message):
    number = random.randint(1, 100)
    await message.answer(f"🎲 Random son: {number}")

@dp.message(Command("password"))
async def password_command(message: types.Message):
    password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    await message.answer(f"🔐 Sizning parolingiz: {password}")

@dp.message()
async def handle_message(message: types.Message):
    text = message.text.strip().lower()

    if re.match(r"^\d+(\s*[\+\-\*\/]\s*\d+)+$", text):
        try:
            result = eval(text)
            await message.answer(f"📊 Natija: {result}")
        except:
            await message.answer("⚠️ Xato ifoda kiritildi.")
        return

    if text.endswith("usd"):
        try:
            amount = int(text.split()[0])
            kurs = 12000  
            result = amount * kurs
            await message.answer(f"💰 {amount} USD = {result} so'm")
        except:
            await message.answer("⚠️ To'g'ri formatda yozing (masalan: 100 usd).")
        return

    try:
        translated = translator.translate(text, src="en", dest="uz")
        if translated and translated.text.lower() != text:
            await message.answer(f"🌍 Tarjima: {translated.text}")
            return
    except Exception as e:
        await message.answer(f"⚠️ Tarjima qilishda xatolik: {e}")
        return

    await message.answer("🤔 Nima demoqchisiz? Meni /start orqali tekshirib ko'ring.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
