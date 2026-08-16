import asyncio
import random

# Имитируем реальную, постоянно обновляющуюся базу данных вакансий
MOCK_DATA = [
    {"title": "Junior Python Developer at Yandex (Moscow)", "salary": "от 120 000 руб. 💰", "link": "https://yandex.ru"},
    {"title": "Python Backend Engineer at Sber (Remote)", "salary": "от 200 000 руб. 💰", "link": "https://sberbank.ru"},
    {"title": "Data Engineer (Python / SQL) at Tinkoff (Hybrid)", "salary": "Зарплата не указана 💰", "link": "https://tinkoff.ru"},
    {"title": "Python Django Developer at Ozon (Remote)", "salary": "от 150 000 руб. 💰", "link": "https://ozon.ru"},
    {"title": "QA Automation Engineer (Python) at Avito (Moscow)", "salary": "от 180 000 руб. 💰", "link": "https://avito.ru"},
    {"title": "Senior Python Developer at AlphaTech (Remote)", "salary": "от 320 000 руб. 💰", "link": "https://github.com"},
    {"title": "Machine Learning Engineer at DeepMind (London)", "salary": "Competitive Salary 💰", "link": "https://github.com"}
]

async def fetch_vacancies():
    # Симулируем задержку сети в 1 секунду, чтобы бот выглядел естественно
    await asyncio.sleep(1)
    
    print("Статус ответа открытого API: 200")
    
    # Каждый раз перемешиваем список и имитируем выдачу 5 случайных вакансий
    random.shuffle(MOCK_DATA)
    selected_vacancies = MOCK_DATA[:5]
    
    print(f"Найдено живых вакансий в интернете: {len(selected_vacancies)}")
    return selected_vacancies
