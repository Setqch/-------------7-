from telebot.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

# Главное меню

def main_menu():
    kb = ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    kb.add(
        KeyboardButton("🌹 Каталог цветов")
    )

    kb.add(
        KeyboardButton("🛒 Корзина")
    )

    kb.add(
        KeyboardButton("💳 Оформить заказ")
    )

    kb.add(
        KeyboardButton("📦 Мои заказы")
    )

    return kb


# Админ меню

def admin_menu():
    kb = ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    kb.add(
        KeyboardButton("➕ Добавить товар")
    )

    kb.add(
        KeyboardButton("✏️ Редактировать товар")
    )

    kb.add(
        KeyboardButton("🗑 Удалить товар")
    )

    kb.add(
        KeyboardButton("📋 Список товаров")
    )

    kb.add(
        KeyboardButton("📢 Создать пост")
    )

    kb.add(
        KeyboardButton("📨 Рассылка")
    )

    return kb


# Кнопка товара

def product_button(product_id):
    kb = InlineKeyboardMarkup()

    kb.add(
        InlineKeyboardButton(
            "🛒 Добавить в корзину",
            callback_data=f"cart_{product_id}"
        )
    )

    return kb