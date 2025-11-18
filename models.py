import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import os

DATABASE = 'perfume_shop.db'

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with tables"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            name TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            image TEXT,
            stock INTEGER DEFAULT 10
        )
    ''')
    
    # Cart table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cart (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (product_id) REFERENCES products (id),
            UNIQUE(user_id, product_id)
        )
    ''')
    
    # Insert sample products if they don't exist
    cursor.execute('SELECT COUNT(*) FROM products')
    if cursor.fetchone()[0] == 0:
        products = [
            ('Lissio', 'A delicate floral scent that captivates the senses.', 750.00, 'Lissio (1).png', 10),
            ('Hau Brall', 'Fresh and invigorating aroma that energizes your day.', 765.00, 'hau brall (1).png', 10),
            ('Branes', 'Warm and sensual fragrance for the confident soul.', 545.00, 'Branes (1).png', 10)
        ]
        cursor.executemany('''
            INSERT INTO products (name, description, price, image, stock)
            VALUES (?, ?, ?, ?, ?)
        ''', products)
    
    conn.commit()
    conn.close()

def create_user(email, password, name=None):
    """Create a new user"""
    try:
        conn = get_db_connection()
        hashed_password = generate_password_hash(password)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO users (email, password, name)
            VALUES (?, ?, ?)
        ''', (email, hashed_password, name))
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return user_id
    except sqlite3.IntegrityError:
        return None

def verify_user(email, password):
    """Verify user credentials"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
    user = cursor.fetchone()
    conn.close()
    
    if user and check_password_hash(user['password'], password):
        return dict(user)
    return None

def get_products():
    """Get all products"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products')
    products = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return products

def get_product(product_id):
    """Get a single product by ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
    product = cursor.fetchone()
    conn.close()
    return dict(product) if product else None

def add_to_cart(user_id, product_id, quantity=1):
    """Add item to cart"""
    conn = get_db_connection()
    cursor = conn.cursor()
    # Check if item already in cart
    cursor.execute('SELECT * FROM cart WHERE user_id = ? AND product_id = ?', (user_id, product_id))
    existing = cursor.fetchone()
    
    if existing:
        cursor.execute('''
            UPDATE cart SET quantity = quantity + ?
            WHERE user_id = ? AND product_id = ?
        ''', (quantity, user_id, product_id))
    else:
        cursor.execute('''
            INSERT INTO cart (user_id, product_id, quantity)
            VALUES (?, ?, ?)
        ''', (user_id, product_id, quantity))
    
    conn.commit()
    conn.close()
    return True

def get_cart(user_id):
    """Get user's cart with product details"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT c.id, c.product_id, c.quantity, p.name, p.price, p.image, p.description
        FROM cart c
        JOIN products p ON c.product_id = p.id
        WHERE c.user_id = ?
    ''', (user_id,))
    cart_items = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return cart_items

def update_cart_item(cart_id, quantity, user_id):
    """Update cart item quantity"""
    conn = get_db_connection()
    cursor = conn.cursor()
    if quantity <= 0:
        cursor.execute('DELETE FROM cart WHERE id = ? AND user_id = ?', (cart_id, user_id))
    else:
        cursor.execute('''
            UPDATE cart SET quantity = ?
            WHERE id = ? AND user_id = ?
        ''', (quantity, cart_id, user_id))
    conn.commit()
    conn.close()
    return True

def remove_from_cart(cart_id, user_id):
    """Remove item from cart"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM cart WHERE id = ? AND user_id = ?', (cart_id, user_id))
    conn.commit()
    conn.close()
    return True

def get_cart_count(user_id):
    """Get total items in cart"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT SUM(quantity) as total FROM cart WHERE user_id = ?', (user_id,))
    result = cursor.fetchone()
    conn.close()
    return result['total'] if result['total'] else 0

