import asyncio
import os
import random

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TOKEN')

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer('Это бот который играет камень ножницы бумага')

@dp.message()
async def play(message: types.Message):
    tools = ['камень', 'ножницы', 'бумага']
    await message.answer('Выбери: камень, ножницы или бумага')
    ai = random.choice(tools)
    player = message.text.lower()
    if player not  in tools:
        await message.answer('Вы вели неправильно!!!')
    else:
        await message.answer(f'Бот выбирает: {ai} ')
        if player == 'камень' and ai == 'ножницы':
           await message.reply('Пользователь выигрывает')
        elif  player== 'ножницы' and ai == 'бумага':
            await message.reply('Пользователь выигрывает')
        elif player == ai:
            await message.reply('Ничья')
        elif player == 'бумага' and ai == 'камень':
            await message.reply ('Пользователь выигрывает')
        else:
            await message.reply('Бот выиграл')

async def main():
    print("Bot started...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
