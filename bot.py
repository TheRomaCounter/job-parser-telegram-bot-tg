import asyncio
import parser
import models
from database import engine, get_db
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command
from apscheduler.schedulers.asyncio import AsyncIOScheduler

models.Base.metadata.create_all(bind=engine)

API_TOKEN = "8696519719:AAEio8jb5_4S8OxH5Oa-MZi7YOLPJmW7Kyw"
# Мой ID чата (бот будет слать уведомления именно вам)
# Мы заберем ваш ID автоматически при первом нажатии /start
USER_CHAT_ID = None 

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# ФУНКЦИЯ ДЛЯ АВТОМАТИЧЕСКОЙ ПРОВЕРКИ ВАКАНСИЙ В ФОНЕ
async def check_new_vacancies_job():
    global USER_CHAT_ID
    # Если вы еще не нажали /start, бот не знает куда слать сообщения
    if not USER_CHAT_ID:
        return
        
    print("⏰ Будильник сработал! Проверяю фоновые вакансии...")
    all_vacancies = await parser.fetch_vacancies()
    db = get_db()
    new_count = 0
    
    for vac in all_vacancies:
        already_sent = db.query(models.SentVacancy).filter(models.SentVacancy.link == vac['link']).first()
        
        if not already_sent:
            text = (
                f"🔔 **НАЙДЕНА НОВАЯ ВАКАНСИЯ В ФОНЕ!**\n\n"
                f"💼 **{vac['title']}**\n"
                f"💰 {vac['salary']}\n"
                f"🔗 [Откликнуться на вакансию]({vac['link']})"
            )
            # Шлем сообщение напрямую пользователю по его ID
            await bot.send_message(chat_id=USER_CHAT_ID, text=text, parse_mode="Markdown", disable_web_page_preview=True)
            
            db_vacancy = models.SentVacancy(link=vac['link'])
            db.add(db_vacancy)
            new_count += 1
            
    db.commit()
    print(f"Фоновая проверка завершена. Отправлено новинок: {new_count}")

# Обработка ручного старта
@dp.message(Command("start"))
async def start_handler(message: Message):
    global USER_CHAT_ID
    USER_CHAT_ID = message.chat.id # Запоминаем ваш ID чата
    await message.answer("Привет! Я активировал фоновый мониторинг. Каждые 30 секунд я буду сам искать новые вакансии и присылать их сюда! 😎")

async def main():
    print("Бот с планировщиком запущен...")
    
    # Настраиваем и включаем наш будильник задач
    scheduler = AsyncIOScheduler()
    # Запускаем функцию проверки каждые 30 секунд
    scheduler.add_job(check_new_vacancies_job, "interval", seconds=30)
    scheduler.start()
    
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
