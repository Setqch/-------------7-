import sqlite3


def connect():
    return sqlite3.connect("flower_shop.db", check_same_thread=False)


db = connect()
cursor = db.cursor()


def create_tables():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tg_id INTEGER UNIQUE,
        name TEXT,
        phone TEXT,
        email TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        photo TEXT,
        name TEXT,
        description TEXT,
        price INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cart(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        product_id INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        total INTEGER,
        status TEXT
    )
    """)

    db.commit()


# ---------- USERS ----------

def add_user(tg_id, name, phone, email):
    cursor.execute(
        "INSERT OR IGNORE INTO users(tg_id,name,phone,email) VALUES(?,?,?,?)",
        (tg_id, name, phone, email)
    )
    db.commit()


def user_exists(tg_id):
    cursor.execute(
        "SELECT * FROM users WHERE tg_id=?",
        (tg_id,)
    )
    return cursor.fetchone()


def get_all_users():
    cursor.execute("SELECT tg_id FROM users")
    return cursor.fetchall()


# ---------- PRODUCTS ----------

def add_product(photo, name, description, price):
    cursor.execute(
        """
        INSERT INTO products(photo,name,description,price)
        VALUES(?,?,?,?)
        """,
        (photo, name, description, price)
    )
    db.commit()


def get_products():
    cursor.execute("SELECT * FROM products")
    return cursor.fetchall()


def get_product(product_id):
    cursor.execute(
        "SELECT * FROM products WHERE id=?",
        (product_id,)
    )
    return cursor.fetchone()


def delete_product(product_id):
    cursor.execute(
        "DELETE FROM products WHERE id=?",
        (product_id,)
    )
    db.commit()


# ---------- CART ----------

def add_to_cart(user_id, product_id):
    cursor.execute(
        """
        INSERT INTO cart(user_id, product_id)
        VALUES(?,?)
        """,
        (user_id, product_id)
    )
    db.commit()


def get_cart(user_id):
    cursor.execute("""
    SELECT products.id,
           products.name,
           products.price
    FROM cart
    JOIN products
    ON cart.product_id = products.id
    WHERE cart.user_id=?
    """, (user_id,))
    return cursor.fetchall()


def clear_cart(user_id):
    cursor.execute(
        "DELETE FROM cart WHERE user_id=?",
        (user_id,)
    )
    db.commit()


# ---------- ORDERS ----------

def create_order(user_id, total):
    cursor.execute(
        """
        INSERT INTO orders(user_id,total,status)
        VALUES(?,?,?)
        """,
        (user_id, total, "Ожидает оплаты")
    )
    db.commit()


def get_orders(user_id):
    cursor.execute(
        """
        SELECT * FROM orders
        WHERE user_id=?
        """,
        (user_id,)
    )
    return cursor.fetchall()