from config import ADMIN_ID
from database import *
from keyboards import admin_menu

admin_state = {}
admin_data = {}


def register_admin_handlers(bot):

    # ==========================
    # OPEN ADMIN PANEL
    # ==========================

    @bot.message_handler(commands=['admin'])
    def admin_panel(message):

        if message.from_user.id != ADMIN_ID:
            return

        bot.send_message(
            message.chat.id,
            "👑 Панель администратора",
            reply_markup=admin_menu()
        )

    # ==========================
    # ADD PRODUCT
    # ==========================

    @bot.message_handler(
        func=lambda m:
        m.text == "➕ Добавить товар"
        and m.from_user.id == ADMIN_ID
    )
    def add_product_start(message):

        bot.send_message(
            message.chat.id,
            "📷 Отправьте фото товара"
        )

        admin_state[message.chat.id] = "photo"

    @bot.message_handler(
        content_types=['photo'],
        func=lambda m:
        admin_state.get(m.chat.id) == "photo"
    )
    def add_photo(message):

        file_id = message.photo[-1].file_id

        admin_data[message.chat.id] = {
            "photo": file_id
        }

        bot.send_message(
            message.chat.id,
            "🌹 Введите название товара"
        )

        admin_state[message.chat.id] = "name"

    @bot.message_handler(
        func=lambda m:
        admin_state.get(m.chat.id) == "name"
    )
    def add_name(message):

        admin_data[message.chat.id]["name"] = message.text

        bot.send_message(
            message.chat.id,
            "📝 Введите описание"
        )

        admin_state[message.chat.id] = "description"

    @bot.message_handler(
        func=lambda m:
        admin_state.get(m.chat.id) == "description"
    )
    def add_description(message):

        admin_data[message.chat.id]["description"] = message.text

        bot.send_message(
            message.chat.id,
            "💰 Введите цену"
        )

        admin_state[message.chat.id] = "price"

    @bot.message_handler(
        func=lambda m:
        admin_state.get(m.chat.id) == "price"
    )
    def add_price(message):

        try:
            price = int(message.text)

        except:
            bot.send_message(
                message.chat.id,
                "Введите число."
            )
            return

        data = admin_data[message.chat.id]

        add_product(
            data["photo"],
            data["name"],
            data["description"],
            price
        )

        bot.send_message(
            message.chat.id,
            "✅ Товар успешно добавлен"
        )

        admin_state.pop(message.chat.id, None)
        admin_data.pop(message.chat.id, None)

    # ==========================
    # PRODUCTS LIST
    # ==========================

    @bot.message_handler(
        func=lambda m:
        m.text == "📋 Список товаров"
        and m.from_user.id == ADMIN_ID
    )
    def products_list(message):

        products = get_products()

        if not products:

            bot.send_message(
                message.chat.id,
                "Список товаров пуст."
            )
            return

        text = "📋 Товары:\n\n"

        for product in products:

            text += (
                f"ID: {product[0]}\n"
                f"🌹 {product[2]}\n"
                f"💰 {product[4]} ₽\n\n"
            )

        bot.send_message(
            message.chat.id,
            text
        )

    # ==========================
    # DELETE PRODUCT
    # ==========================

    @bot.message_handler(
        func=lambda m:
        m.text == "🗑 Удалить товар"
        and m.from_user.id == ADMIN_ID
    )
    def delete_product_start(message):

        products = get_products()

        if not products:

            bot.send_message(
                message.chat.id,
                "Нет товаров."
            )
            return

        text = "Введите ID товара:\n\n"

        for product in products:

            text += (
                f"{product[0]} - "
                f"{product[2]}\n"
            )

        bot.send_message(
            message.chat.id,
            text
        )

        admin_state[message.chat.id] = "delete_product"

    @bot.message_handler(
        func=lambda m:
        admin_state.get(m.chat.id) == "delete_product"
    )
    def delete_product_finish(message):

        try:

            product_id = int(message.text)

            delete_product(product_id)

            bot.send_message(
                message.chat.id,
                "✅ Товар удалён"
            )

        except:

            bot.send_message(
                message.chat.id,
                "Ошибка удаления"
            )

        admin_state.pop(message.chat.id, None)

    # ==========================
    # EDIT PRODUCT
    # ==========================

    @bot.message_handler(
        func=lambda m:
        m.text == "✏️ Редактировать товар"
        and m.from_user.id == ADMIN_ID
    )
    def edit_product(message):

        bot.send_message(
            message.chat.id,
            "⚠️ Функция редактирования будет добавлена отдельно.\n"
            "Сейчас можно удалить и создать товар заново."
        )

    # ==========================
    # CREATE POST
    # ==========================

    @bot.message_handler(
        func=lambda m:
        m.text == "📢 Создать пост"
        and m.from_user.id == ADMIN_ID
    )
    def create_post(message):

        bot.send_message(
            message.chat.id,
            "Введите текст поста:"
        )

        admin_state[message.chat.id] = "post"

    @bot.message_handler(
        func=lambda m:
        admin_state.get(m.chat.id) == "post"
    )
    def save_post(message):

        text = message.text

        bot.send_message(
            message.chat.id,
            "Предпросмотр поста:\n\n" + text
        )

        admin_state.pop(message.chat.id, None)

    # ==========================
    # MAILING
    # ==========================

    @bot.message_handler(
        func=lambda m:
        m.text == "📨 Рассылка"
        and m.from_user.id == ADMIN_ID
    )
    def mailing_start(message):

        bot.send_message(
            message.chat.id,
            "Введите текст рассылки:"
        )

        admin_state[message.chat.id] = "mailing"

    @bot.message_handler(
        func=lambda m:
        admin_state.get(m.chat.id) == "mailing"
    )
    def mailing_send(message):

        users = get_all_users()

        sent = 0

        for user in users:

            try:

                bot.send_message(
                    user[0],
                    f"📢 Новость магазина\n\n{message.text}"
                )

                sent += 1

            except:
                pass

        bot.send_message(
            message.chat.id,
            f"✅ Рассылка завершена.\n"
            f"Отправлено: {sent}"
        )

        admin_state.pop(message.chat.id, None)