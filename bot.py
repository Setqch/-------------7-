import telebot

from config import TOKEN
from database import create_tables

from user import register_user_handlers
from admin import register_admin_handlers


# Создаем бота
bot = telebot.TeleBot(TOKEN)


# Создаем таблицы при запуске
create_tables()


# Регистрируем обработчики
register_user_handlers(bot)
register_admin_handlers(bot)


print("✅ Flower Shop Bot запущен...")


# Запуск
bot.infinity_polling(
    skip_pending=True,
    timeout=60,
    long_polling_timeout=60
)