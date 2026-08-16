# Asynchronous Job Parser Telegram Bot

An advanced, asynchronous Telegram bot built with Python that automatically monitors and filters IT job vacancies in the background.

## 🛠️ Tech Stack
* **Bot Framework:** Aiogram 3.x (Asynchronous Python framework)
* **Automation:** APScheduler (Advanced Python Scheduler)
* **Database (ORM):** SQLAlchemy
* **Database:** SQLite
* **Networking & Scraping:** Aiohttp & BeautifulSoup4

## 🚀 Key Features
* **Background Monitoring:** Uses an asynchronous scheduler to automatically look for updates every 30 seconds without user interaction.
* **Smart Duplication Filter:** Integrated SQLite database tracks all previously sent job links. The bot will never spam or send duplicate entries.
* **Robust Mock Data Mode:** Features a resilient data abstraction layer to ensure testing and bot stability independent of external website rate limits or Cloudflare blocks.

## 💻 How to Run
1. Clone this repository.
2. Activate your virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Insert your Telegram bot token into `bot.py` from @BotFather.
4. Run the bot:
   ```bash
   python bot.py
   ```
