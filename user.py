from telebot import types
from keyboards import main_menu, product_button
from database import *

user_state = {}

registration_data = {}


def register_user_handlers(bot):

    # =========================
    # START
    # =========================

    @bot.message_handler(commands=['start'])
    def start(message):

        user = user_exists(message.from_user.id)

        if user:
            bot.send_message(
                message.chat.id,
                "🌷 Добро пожаловать в магазин цветов!",
                reply_markup=main_menu()
            )
            return

        registration_data[message.chat.id] = {}

        bot.send_message(
            message.chat.id,
            "🌸 Добро пожаловать!\n\nВведите ваше имя:"
        )

        user_state[message.chat.id] = "name"

    # =========================
    # REGISTRATION
    # =========================

    @bot.message_handler(func=lambda m: user_state.get(m.chat.id) == "name")
    def get_name(message):

        registration_data[message.chat.id]["name"] = message.text

        bot.send_message(
            message.chat.id,
            "📱 Введите номер телефона:"
        )

        user_state[message.chat.id] = "phone"

    @bot.message_handler(func=lambda m: user_state.get(m.chat.id) == "phone")
    def get_phone(message):

        registration_data[message.chat.id]["phone"] = message.text

        bot.send_message(
            message.chat.id,
            "📧 Введите Email:"
        )

        user_state[message.chat.id] = "email"

    @bot.message_handler(func=lambda m: user_state.get(m.chat.id) == "email")
    def get_email(message):

        registration_data[message.chat.id]["email"] = message.text

        data = registration_data[message.chat.id]

        add_user(
            message.from_user.id,
            data["name"],
            data["phone"],
            data["email"]
        )

        bot.send_message(
            message.chat.id,
            "✅ Регистрация успешно завершена!",
            reply_markup=main_menu()
        )

        user_state.pop(message.chat.id, None)
        registration_data.pop(message.chat.id, None)

    # =========================
    # CATALOG
    # =========================

    @bot.message_handler(func=lambda m: m.text == "🌹 Каталог цветов")
    def catalog(message):

        products = get_products()

        if not products:
            bot.send_message(
                message.chat.id,
                "😔 Товаров пока нет."
            )
            return

        for product in products:

            product_id = product[0]
            photo = product[1]
            name = product[2]
            description = product[3]
            price = product[4]

            text = (
                f"🌹 {name}\n\n"
                f"📝 {description}\n\n"
                f"💰 Цена: {price} ₽"
            )

            try:

                bot.send_photo(
                    message.chat.id,
                    photo,
                    caption=text,
                    reply_markup=product_button(product_id)
                )

            except:

                bot.send_message(
                    message.chat.id,
                    text,
                    reply_markup=product_button(product_id)
                )

    # =========================
    # ADD TO CART
    # =========================

    @bot.callback_query_handler(
        func=lambda call: call.data.startswith("cart_")
    )
    def add_cart(call):

        product_id = int(call.data.split("_")[1])

        add_to_cart(
            call.from_user.id,
            product_id
        )

        bot.answer_callback_query(
            call.id,
            "✅ Добавлено в корзину"
        )

    # =========================
    # CART
    # =========================

    @bot.message_handler(func=lambda m: m.text == "🛒 Корзина")
    def cart(message):

        products = get_cart(
            message.from_user.id
        )

        if not products:

            bot.send_message(
                message.chat.id,
                "🛒 Корзина пуста."
            )
            return

        text = "🛒 Ваша корзина:\n\n"

        total = 0

        for product in products:

            name = product[1]
            price = product[2]

            total += price

            text += (
                f"🌹 {name}\n"
                f"💰 {price} ₽\n\n"
            )

        text += f"\n💳 Итого: {total} ₽"

        keyboard = types.InlineKeyboardMarkup()

        keyboard.add(
            types.InlineKeyboardButton(
                "🗑 Очистить корзину",
                callback_data="clear_cart"
            )
        )

        bot.send_message(
            message.chat.id,
            text,
            reply_markup=keyboard
        )

    # =========================
    # CLEAR CART
    # =========================

    @bot.callback_query_handler(
        func=lambda call: call.data == "clear_cart"
    )
    def clear_user_cart(call):

        clear_cart(
            call.from_user.id
        )

        bot.answer_callback_query(
            call.id,
            "Корзина очищена"
        )

        bot.edit_message_text(
            "🗑 Корзина очищена",
            call.message.chat.id,
            call.message.message_id
        )

    # =========================
    # CREATE ORDER
    # =========================

    @bot.message_handler(
        func=lambda m: m.text == "💳 Оформить заказ"
    )
    def order(message):

        products = get_cart(
            message.from_user.id
        )

        if not products:

            bot.send_message(
                message.chat.id,
                "🛒 Корзина пуста."
            )
            return

        total = 0

        for product in products:
            total += product[2]

        create_order(
            message.from_user.id,
            total
        )

        clear_cart(
            message.from_user.id
        )

        bot.send_message(
            message.chat.id,
            f"""
✅ Заказ успешно создан

💰 Сумма: {total} ₽

📌 Статус:
Ожидает оплаты

🏦 В будущем здесь будет подключена оплата через СБП.
"""
        )

    # =========================
    # ORDERS
    # =========================

    @bot.message_handler(
        func=lambda m: m.text == "📦 Мои заказы"
    )
    def orders(message):

        user_orders = get_orders(
            message.from_user.id
        )

        if not user_orders:

            bot.send_message(
                message.chat.id,
                "📦 У вас пока нет заказов."
            )
            return

        text = "📦 Ваши заказы:\n\n"

        for order in user_orders:

            order_id = order[0]
            total = order[2]
            status = order[3]

            text += (
                f"Заказ №{order_id}\n"
                f"💰 {total} ₽\n"
                f"📌 {status}\n\n"
            )

        bot.send_message(
            message.chat.id,
            text
        )