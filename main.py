import asyncio
import random
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token='8711207060:AAGplmGxMMNn7AhNLzhdI3RR4rpfgn_0QHI')
dp = Dispatcher()

riddles = {
    "🍎📱": "apple",
    "🐍💻": "python",
    "🎮🕹️": "game",
    "🚗⚡": "tesla",
    "🐦💬": "twitter",
    "🎬🍿": "movie",
    "🧊🚢": "titanic",
    "🦇🧍‍♂️": "batman",
    "🕷️🧍‍♂️": "spiderman",
    "🧙‍♂️💍": "gandalf",
    "👑🦁": "lion king",
    "🐼🥋": "kung fu panda",
    "🚀🌕": "moon",
    "🍕🐢": "ninja turtles",
    "👻🔫": "ghostbusters",
    "🧟‍♂️🌍": "zombie",
    "🐲🔥": "dragon",
    "❄️👑": "frozen",
    "🧑‍🚀🌌": "astronaut",
    "🦖🏝️": "jurassic park",
    "👨‍🍳🍔": "chef",
    "🐭👑": "mickey",
    "🧸🍯": "winnie pooh",
    "🦸‍♂️🛡️": "captain america",
    "⚡🧙‍♂️": "harry potter"
}

current_answer = None
time_limit = 20


async def start_timer(message: Message):
    global current_answer

    await asyncio.sleep(time_limit)

    if current_answer is not None:
        await message.answer("⏰ Время вышло!")
        current_answer = None


async def send_riddle(message: Message):
    global current_answer

    emoji, answer = random.choice(list(riddles.items()))
    current_answer = answer

    await message.answer(
        f"Угадай слово:\n{emoji}\n⏳ У тебя {time_limit} секунд!"
    )

    asyncio.create_task(start_timer(message))


@dp.message(CommandStart())
async def start(message: Message):
    await send_riddle(message)


@dp.message()
async def check_answer(message: Message):
    global current_answer
    global time_limit

    if current_answer is None:
        return

    if message.text.lower() == current_answer:
        await message.answer("✅ Правильно!")

        current_answer = None

        if time_limit > 10:
            time_limit -= 2

        await send_riddle(message)

    else:
        await message.answer("❌ Неправильно, попробуй ещё.")


async def main():
    await dp.start_polling(bot)


asyncio.run(main())
