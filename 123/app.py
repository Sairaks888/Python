from flask import Flask, render_template, request
from mysql.connector import connect, Error

app = Flask(__name__)

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'test',
}

# Наш SQL-запрос с JOIN
QUERY_JOIN = """
    SELECT 
        products.name AS product_name, 
        categories.name AS category_name
    FROM products
    LEFT JOIN categories ON categories.id = products.category_id
"""

def setup_demo_tables():
    """Создает таблицы и наполняет их данными для демонстрации JOIN"""
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                # Создаем таблицы (если их нет)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS categories (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(50) NOT NULL
                    )
                """)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS products (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(100) NOT NULL,
                        price INT,
                        quantity INT,
                        category_id INT,
                        FOREIGN KEY (category_id) REFERENCES categories(id)
                    )
                """)
                
                # Проверяем, есть ли данные, если нет — добавляем
                cursor.execute("SELECT COUNT(*) FROM categories")
                if cursor.fetchone()[0] == 0:
                    cursor.executemany("INSERT INTO categories (name) VALUES (%s)", 
                                       [('Электроника',), ('Одежда',), ('Книги',)])
                    cursor.executemany(
                        "INSERT INTO products (name, price, quantity, category_id) VALUES (%s, %s, %s, %s)", 
                        [
                            ('Смартфон', 50000, 10, 1),
                            ('Ноутбук', 80000, 5, 1),
                            ('Футболка', 2000, 50, 2),
                            ('Джинсы', 5000, 20, 2),
                            ('Роман "Война и мир"', 1500, 30, 3),
                            ('Наушники', 3000, 15, 1) # Еще один товар в электронике
                        ]
                    )
                    connection.commit()
                    print("Тестовые таблицы products и categories наполнены данными.")
    except Error as e:
        print(f"Ошибка при создании таблиц: {e}")

@app.route('/')
def index():
    setup_demo_tables()
    
    result = []
    columns = []
    error_msg = None

    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(QUERY_JOIN)
                result = cursor.fetchall()
                
                if cursor.description:
                    columns = [col[0] for col in cursor.description]
                
                # Вывод в консоль
                print(f"\n--- Задание: JOIN товаров и категорий ---")
                print(f"SQL: {QUERY_JOIN.strip()}")
                for row in result:
                    print(row)

    except Error as e:
        error_msg = str(e)
        print(f"Ошибка: {e}")

    return render_template(
        'index.html', 
        query=QUERY_JOIN.strip(),
        users=result, 
        columns=columns,
        error=error_msg
    )

if __name__ == '__main__':
    app.run(debug=True)