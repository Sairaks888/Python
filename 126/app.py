from flask import Flask, render_template, request
from mysql.connector import connect, Error

app = Flask(__name__)

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'test',
}

# Запросы для заданий 2, 3 и 4
QUERIES = {
    'task2': {
        'title': '№2: Категория + Родитель',
        'sql': """
            SELECT 
                child.name AS category_name, 
                parent.name AS parent_name
            FROM tree_categories child
            LEFT JOIN tree_categories parent ON parent.id = child.parent_id
        """
    },
    'task3': {
        'title': '№3: Категория + Родитель + Прародитель',
        'sql': """
            SELECT 
                child.name AS category_name, 
                parent.name AS parent_name,
                grandparent.name AS grandparent_name
            FROM tree_categories child
            LEFT JOIN tree_categories parent ON parent.id = child.parent_id
            LEFT JOIN tree_categories grandparent ON grandparent.id = parent.parent_id
        """
    },
    'task4': {
        'title': '№4: Категория + Родитель + Прародитель + Прапрародитель',
        'sql': """
            SELECT 
                child.name AS category_name, 
                parent.name AS parent_name,
                grandparent.name AS grandparent_name,
                great_grandparent.name AS great_grandparent_name
            FROM tree_categories child
            LEFT JOIN tree_categories parent ON parent.id = child.parent_id
            LEFT JOIN tree_categories grandparent ON grandparent.id = parent.parent_id
            LEFT JOIN tree_categories great_grandparent ON great_grandparent.id = grandparent.parent_id
        """
    }
}

def setup_tree_tables():
    """Создает и наполняет таблицу категорий с иерархией"""
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                # Создаем таблицу
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS tree_categories (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(50) NOT NULL,
                        parent_id INT,
                        FOREIGN KEY (parent_id) REFERENCES tree_categories(id)
                    )
                """)

                # Наполняем данными (если пусто)
                cursor.execute("SELECT COUNT(*) FROM tree_categories")
                if cursor.fetchone()[0] == 0:
                    # Электроника -> Смартфоны -> iPhone -> iPhone 15
                    cursor.executemany("INSERT INTO tree_categories (id, name, parent_id) VALUES (%s, %s, %s)", [
                        (1, 'Электроника', None),
                        (2, 'Смартфоны', 1),
                        (3, 'iPhone', 2),
                        (4, 'iPhone 15', 3),
                        (5, 'Ноутбуки', 1),
                        (6, 'MacBook', 5),
                        (7, 'Одежда', None)
                    ])
                    connection.commit()
                    print("Таблица tree_categories (иерархия) создана и заполнена.")
    except Error as e:
        print(f"Ошибка создания таблицы: {e}")

@app.route('/')
def index():
    setup_tree_tables()
    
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