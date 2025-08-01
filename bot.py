import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.exceptions import TelegramBadRequest

# Конфигурация
BOT_TOKEN = '8216429256:AAEde5JUGNUK0fYkjaFajuL12hYys24GScQ'
CHANNEL_USERNAME = '@thetijohn'  # с @!
GUIDE_URL = 'https://telegra.ph/OTEKIPOLNYJ-GAJD-07-29'

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

# Команда /start
@dp.message(F.text == "/start")
async def start(message: types.Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔗 Подписаться", url=f"https://t.me/{CHANNEL_USERNAME[1:]}")],
        [InlineKeyboardButton(text="✅ Проверить подписку", callback_data="check_sub")]
    ])
    await message.answer(
        "👋 Привет! Чтобы получить гайд, подпишись на канал и нажми кнопку ниже:",
        reply_markup=keyboard
    )

# Проверка подписки
@dp.callback_query(F.data == "check_sub")
async def check_subscription(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    try:
        member = await bot.get_chat_member(chat_id=CHANNEL_USERNAME, user_id=user_id)
        if member.status in ['member', 'administrator', 'creator']:
            await callback.message.edit_text(
                f"✅ Вы подписаны!\nВот ваш гайд: {GUIDE_URL}"
            )
        else:
            raise ValueError("Not a member")
    except (TelegramBadRequest, ValueError):
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🔗 Подписаться", url=f"https://t.me/{CHANNEL_USERNAME[1:]}")],
            [InlineKeyboardButton(text="🔁 Проверить снова", callback_data="check_sub")]
        ])
        await callback.message.edit_text(
            "❌ Вы не подписаны на канал.\nПодпишитесь и нажмите кнопку снова:",
            reply_markup=keyboard
        )
    except Exception as e:
        print(e)
        await callback.message.edit_text("⚠️ Ошибка. Попробуйте позже.")

# Запуск
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
