import asyncio
import datetime
import os
from telegram import Bot

TOKEN = "8374183925:AAF5dqdFtdUN4ToawgoXchPSx0r31rt1Xns"  # вставьте сюда
CHAT_ID = "-1003279754772"  # вставьте сюда

bot = Bot(token=TOKEN)

def get_message():
    weekday = datetime.datetime.now().weekday()
    # ПН=0, ВТ=1, СР=2, ЧТ=3, ПТ=4, СБ=5, ВС=6
    
    schedule = {
        0: None,  # Понедельник - сообщений нет
        1: None,  # Вторник - сообщений нет
        2: None,  # Среда - сообщений нет
        3: "📅 Сегодня до 20:00 - принимаю заказ на кухню",  # Четверг
        4: "📅 Сегодня до 23:00 - принимаю заказ на кухню",          # Пятница
        5: "📅 Сегодня до 23:00 - принимаю заказ на кухню",        # Суббота
        6: "📅 Сегодня до 20:00 - принимаю заказ на кухню",  # Воскресенье
    }
    
    return schedule.get(weekday, None)

async def main():
    msg = get_message()
    if msg:
        await bot.send_message(chat_id=CHAT_ID, text=msg)
        print(f"✅ Отправлено: {msg}")
    else:
        print("ℹ️ Сегодня отправлять не нужно")

if name == "__main__":
    asyncio.run(main())