import logging
from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from deep_translator import GoogleTranslator

API_TOKEN = "8308096098:AAEADOtqE9AHURbSOwo360C4o-BUDRa_iGo"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Foydalanuvchi tanlagan til saqlanadi
user_language = {}

# 10 ta til
languages = {
    "🇺🇿 Uzbek": "uz",
    "🇷🇺 Russian": "ru",
    "🇬🇧 English": "en",
    "🇹🇷 Turkish": "tr",
    "🇰🇿 Kazakh": "kk",
    "🇰🇬 Kyrgyz": "ky",
    "🇹🇯 Tajik": "tg",
    "🇦🇪 Arabic": "ar",
    "🇨🇳 Chinese": "zh-CN",
    "🇰🇷 Korean": "ko"
}


# Til tanlash klaviaturasi
def language_keyboard():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    for lang in languages:
        kb.add(KeyboardButton(lang))
    return kb


# Asosiy menyu
def main_menu():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add("🌍 Change Language")
    return kb


@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer(
        "🌍 Tilni tanlang / Choose language",
        reply_markup=language_keyboard()
    )


@dp.message_handler(lambda message: message.text in languages)
async def set_language(message: types.Message):
    user_language[message.from_user.id] = languages[message.text]

    await message.answer(
        "✅ Til saqlandi. Endi matn yuboring.",
        reply_markup=main_menu()
    )


@dp.message_handler()
async def translate_text(message: types.Message):
    user_id = message.from_user.id

    if user_id not in user_language:
        await message.answer("Avval tilni tanlang.",
                             reply_markup=language_keyboard())
        return

    if message.text == "🌍 Change Language":
        await message.answer("Tilni qayta tanlang:",
                             reply_markup=language_keyboard())
        return

    target_lang = user_language[user_id]

    try:
        translated = GoogleTranslator(
            source='auto',
            target=target_lang
        ).translate(message.text)

        await message.answer(f"🌎 Tarjima:\n\n{translated}")

    except Exception as e:
        await message.answer("❌ Tarjima qilishda xatolik.")


if name == "main":
    executor.start_polling(dp, skip_updates=True)
