import asyncio
import random
import os
from aiogram import Bot, Dispatcher, types

TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

where_answers = [
    "Он ушёл за хлебом… в параллельную вселенную.",
    "Где он? Учёные всё ещё спорят.",
    "Последний раз его видели в зоне «не беспокоить».",
    "Он в пути… уже третий год подряд.",
    "Он в режиме энергосбережения.",
    "Ошибка 404: человек не найден.",
    "Он просто вышел из системы.",
]

who_answers = [
    "Он — баг в системе реальности.",
    "NPC с функцией случайных появлений.",
    "Скрытый персонаж этой симуляции.",
    "Человек, который живёт в режиме «потом разберусь».",
    "Он — эксперимент вселенной.",
]

@dp.message()
async def handler(message: types.Message):
    text = message.text.lower()

    if "где он" in text:
        await message.answer(random.choice(where_answers))

    elif "кто он" in text:
        await message.answer(random.choice(who_answers))

    else:
        await message.answer("Пиши: «Где он?» или «Кто он?»")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())