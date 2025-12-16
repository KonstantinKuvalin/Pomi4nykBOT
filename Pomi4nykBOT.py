import logging
import httpx
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

# --- НАЛАШТУВАННЯ ---
BOT_TOKEN = "8378039336:AAE_cimbYLXt1dutPvl3risdbujGQPFqmpE"
WEATHER_API_KEY = "c02775525441b7b5653ec4df025091b6"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- /start ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привіт 👋\n"
        "Я бот погоди 🌤\n\n"
        "Використай команду:\n"
        "/weather <місто>\n\n"
        "Наприклад:\n"
        "/weather Олександрія"
    )

# --- /weather ---
async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Використай: /weather <місто>")
        return

    city = " ".join(context.args)

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=ua"
    )

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    if response.status_code != 200:
        await update.message.reply_text("Не вдалося отримати погоду 😢")
        return

    data = response.json()

    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    desc = data["weather"][0]["description"]

    await update.message.reply_text(
        f"🌤 Погода у *{city}*\n"
        f"🌡 Температура: {temp}°C\n"
        f"🤔 Відчувається як: {feels}°C\n"
        f"☁️ {desc}",
        parse_mode="Markdown"
    )

    logger.info(f"Handled /weather for {city}")

# --- ЗАПУСК ---
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("weather", weather))

    logger.info("Bot started 🟢")
    app.run_polling()

if __name__ == "__main__":
    main()