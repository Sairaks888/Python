from flask import Flask, render_template
from mysql.connector import connect, Error

app = Flask(__name__)

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'test',
}

# Запрос для Задания №2
SQL_QUERY = """
    SELECT 
        p.name AS product_name, 
        c.name AS category_name
    FROM mm_products p
    LEFT JOIN products_categories pc ON pc.product_id = p.id
    LEFT JOIN mm_categories c ON c.id = pc.category_id
    ORDER BY p.id, c.id
"""

def setup_mm_tables():
    """Создает и наполняет таблицы для связи "многие ко многим" (Задание №1)"""
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                # 1. Таблица товаров
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS mm_products (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(100) NOT NULL
                    )
                """)
                # 2. Таблица категорий
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS mm_categories (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(50) NOT NULL
                    )
                """)
                # 3. Таблица связи
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS products_categories (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        product_id INT,
                        category_id INT,
                        FOREIGN KEY (product_id) REFERENCES mm_products(id),
                        FOREIGN KEY (category_id) REFERENCES mm_categories(id)
                    )
                """)

                # Наполняем данными (если пусто)
                cursor.execute("SELECT COUNT(*) FROM mm_products")
                if cursor.fetchone()[0] == 0:
                    cursor.executemany("INSERT INTO mm_products (name) VALUES (%s)", 
                                       [('Смартфон',), ('Ноутбук',), ('Футболка',), ('Книга',)])
                    
                    cursor.executemany("INSERT INTO mm_categories (name) VALUES (%s)", 
                                       [('Электроника',), ('Гаджеты',), ('Одежда',), ('Подарки',)])
                    
                    # Товар 1 (Смартфон) -> Электроника (1), Гаджеты (2), Подарки (4)
                    # Товар 2 (Ноутбук) -> Электроника (1), Подарки (4)
                    # Товар 3 (Футболка) -> Одежда (3)
                    # Товар 4 (Книга) -> Подарки (4)
                    cursor.executemany("INSERT INTO products_categories (product_id, category_id) VALUES (%s, %s)", 
                                       [
                                           (1, 1), (1, 2), (1, 4),
                                           (2, 1), (2, 4),
                                           (3, 3),
                                           (4, 4)
                                       ])
                    connection.commit()
                    print("Таблицы связей (M:M) созданы и заполнены.")
    except Error as e:
        print(f"Ошибка создания таблиц: {e}")

@app.route('/')
def index():
    setup_mm_tables()
    
    error_msg = None
    grouped_data = {}

    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor(dictionary=True) as cursor:
                # Выполняем Задание №2
                cursor.execute(SQL_QUERY)
                result = cursor.fetchall()
                
                # Выполняем конвертацию из Задания №3 (код из урока)
                for row in result:
                    product_name = row['product_name']
                    category_name = row['category_name']
                    
                    if product_name not in grouped_data:
                        grouped_data[product_name] = []
                    if category_name is not None:
                        grouped_data[product_name].append(category_name)
                
                print("\n--- Плоский список из БД ---")
                for row in result:
                    print(row)
                    
                print("\n--- Сгруппированный словарь ---")
                for k, v in grouped_data.items():
                    print(f"{k}: {v}")

    except Error as e:
        error_msg = str(e)
        print(f"Ошибка: {e}")

    return render_template(
        'index.html', 
        query=SQL_QUERY.strip(),
        data=grouped_data,
        error=error_msg
    )

if __name__ == '__main__':
    app.run(debug=True)