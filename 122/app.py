from flask import Flask, render_template, request
from mysql.connector import connect, Error

app = Flask(__name__)

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'test',
}

# Текстовое описание структуры (для вывода на сайте)
DESCRIPTIONS = {
    'shop': (
        '№1: Товары и Категории',
        'Вместо того чтобы писать категорию в каждой строке товара, мы создаем справочник категорий и ссылаемся на него.',
        'products', 'categories'
    ),
    'rivers': (
        '№2: Реки и Моря',
        'Море — это справочник. У реки есть только ID моря, в которое она впадает.',
        'rivers', 'seas'
    ),
    'cities': (
        '№3: Города и Страны',
        'Страна — справочник. У города есть только ID страны, к которой он относится.',
        'cities', 'countries'
    )
}

def create_tables():
    """Создает все таблицы в БД test для демонстрации"""
    queries = [
        # Задание 1: Магазин
        "CREATE TABLE IF NOT EXISTS categories (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50) NOT NULL)",
        "CREATE TABLE IF NOT EXISTS products (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL, price INT, quantity INT, category_id INT, FOREIGN KEY (category_id) REFERENCES categories(id))",
        
        # Задание 2: Реки и Моря
        "CREATE TABLE IF NOT EXISTS seas (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50) NOT NULL)",
        "CREATE TABLE IF NOT EXISTS rivers (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50) NOT NULL, length INT, sea_id INT, FOREIGN KEY (sea_id) REFERENCES seas(id))",
        
        # Задание 3: Города и Страны
        "CREATE TABLE IF NOT EXISTS countries (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50) NOT NULL)",
        "CREATE TABLE IF NOT EXISTS cities (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50) NOT NULL, population INT, country_id INT, FOREIGN KEY (country_id) REFERENCES countries(id))"
    ]
    
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                for q in queries:
                    cursor.execute(q)
                connection.commit()
    except Error as e:
        print(f"Ошибка при создании таблиц: {e}")

def get_table_data(table_name):
    """Достает структуру таблицы (имена колонок)"""
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor(dictionary=True) as cursor:
                # Берем 1 пустую строку, чтобы узнать названия колонок
                cursor.execute(f"SELECT * FROM {table_name} LIMIT 0")
                columns = [col[0] for col in cursor.description]
                return columns
    except Error:
        return []

@app.route('/')
def index():
    task = request.args.get('task', 'shop')
    task_data = DESCRIPTIONS.get(task, DESCRIPTIONS['shop'])
    
    title, description, table_main, table_ref = task_data
    
    # Получаем колонки для отображения на схеме
    main_cols = get_table_data(table_main)
    ref_cols = get_table_data(table_ref)

    return render_template(
        'index.html',
        tasks=DESCRIPTIONS,
        selected_task=task,
        title=title,
        description=description,
        table_main=table_main,
        table_ref=table_ref,
        main_cols=main_cols,
        ref_cols=ref_cols
    )

if __name__ == '__main__':
    print("Инициализация таблиц в базе данных 'test'...")
    create_tables()
    app.run(debug=True)