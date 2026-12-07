from flask import Flask, render_template, request
from mysql.connector import connect, Error

app = Flask(__name__)

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'test',
}

# --- Запросы для заданий ---
QUERIES = {
    'task2': {
        'title': '№2: Товары + Подкатегории + Категории',
        'sql': """
            SELECT 
                p.name AS product_name, 
                sub.name AS subcategory_name, 
                cat.name AS category_name
            FROM shop_products p
            LEFT JOIN shop_subcategories sub ON sub.id = p.subcategory_id
            LEFT JOIN shop_categories cat ON cat.id = sub.category_id
        """
    },
    'task3': {
        'title': '№3: Подкатегории + Категории',
        'sql': """
            SELECT 
                sub.name AS subcategory_name, 
                cat.name AS category_name
            FROM shop_subcategories sub
            LEFT JOIN shop_categories cat ON cat.id = sub.category_id
        """
    }
}

def setup_shop_tables():
    """Создает и наполняет три таблицы для задания."""
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                # 1. Категории
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS shop_categories (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(50) NOT NULL
                    )
                """)
                # 2. Подкатегории (связь с категориями)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS shop_subcategories (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(50) NOT NULL,
                        category_id INT,
                        FOREIGN KEY (category_id) REFERENCES shop_categories(id)
                    )
                """)
                # 3. Товары (связь с подкатегориями)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS shop_products (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(100) NOT NULL,
                        price INT,
                        subcategory_id INT,
                        FOREIGN KEY (subcategory_id) REFERENCES shop_subcategories(id)
                    )
                """)

                # Наполнение данными
                cursor.execute("SELECT COUNT(*) FROM shop_categories")
                if cursor.fetchone()[0] == 0:
                    # Категории
                    cursor.executemany("INSERT INTO shop_categories (name) VALUES (%s)", 
                                       [('Электроника',), ('Одежда',)])
                    # Подкатегории
                    cursor.executemany("INSERT INTO shop_subcategories (name, category_id) VALUES (%s, %s)", 
                                       [('Смартфоны', 1), ('Ноутбуки', 1), ('Футболки', 2), ('Джинсы', 2)])
                    # Товары
                    cursor.executemany("INSERT INTO shop_products (name, price, subcategory_id) VALUES (%s, %s, %s)", 
                                       [
                                           ('iPhone 15', 100000, 1), 
                                           ('Samsung S24', 90000, 1),
                                           ('MacBook Air', 150000, 2),
                                           ('Белая футболка', 2000, 3),
                                           ('Синие джинсы', 5000, 4)
                                       ])
                    connection.commit()
                    print("Таблицы магазина (3 уровня) созданы и заполнены.")
    except Error as e:
        print(f"Ошибка создания таблиц: {e}")

@app.route('/')
def index():
    setup_shop_tables()
    
    task_key = request.args.get('task', 'task2')
    task_data = QUERIES.get(task_key, QUERIES['task2'])
    
    result = []
    columns = []
    error_msg = None

    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(task_data['sql'])
                result = cursor.fetchall()
                
                if cursor.description:
                    columns = [col[0] for col in cursor.description]
                
                print(f"\n--- {task_data['title']} ---")
                print(f"SQL: {task_data['sql'].strip()}")
                for row in result:
                    print(row)

    except Error as e:
        error_msg = str(e)
        print(f"Ошибка: {e}")

    return render_template(
        'index.html', 
        tasks=QUERIES,
        selected_task=task_key,
        title=task_data['title'],
        query=task_data['sql'].strip(),
        users=result, 
        columns=columns,
        error=error_msg
    )

if __name__ == '__main__':
    app.run(debug=True)