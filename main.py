import asyncio

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

BOT_TOKEN = "1788680340:AAExSyS1HJrV0jVJt50084bv1IFKxJdbEpU"
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command(commands=["start"]))
async def start_command(message: types.Message):
    await message.answer(message.text)


@dp.message(Command("send"))
async def send_messages(message: types.Message):
    sending_message = message.text[len("/send "):].strip()

    if not sending_message:
        await message.reply(
            "❌ Please include a message after /send.\nExample: `/send Hello team!`",
            parse_mode="Markdown"
        )
        return

    target_chat_id = 1883350185  # Replace with your real chat ID
    await bot.send_message(chat_id=target_chat_id, text=sending_message)
    target_chat_id1 = 6474597536  # Replace with your real chat ID
    await bot.send_message(chat_id=target_chat_id1, text=sending_message)
    await message.reply("✅ Message sent successfully!")


@dp.message()
async def get_messages(message: types.Message):
    await bot.send_message(
        chat_id=1622920687,
        text=f"📩 Message from: {message.from_user.full_name}\n\n💬 {message.text}"
    )


async def main():
    print("🤖 Bot is running...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
