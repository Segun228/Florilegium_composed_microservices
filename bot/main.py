import os
import logging
from fastapi import FastAPI
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from dotenv import load_dotenv

from app.handlers.router import admin_router, user_router
from app.middlewares.antiflud import ThrottlingMiddleware
import app.handlers.admin_handlers  # noqa: F401
import app.handlers.user_handlers   # noqa: F401

load_dotenv()

logging.basicConfig(level=logging.DEBUG, format="%(asctime)s - %(levelname)s - %(message)s")

BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    logging.error("No token provided")
    raise ValueError("No token provided")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
dp.message.middleware(ThrottlingMiddleware(limit=0.5))
dp.include_router(admin_router)
dp.include_router(user_router)

app = FastAPI()

@app.get("/")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import asyncio

    async def main():
        logging.info("Starting bot with long polling")
        await dp.start_polling(bot)

    asyncio.run(main())