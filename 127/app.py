from flask import Flask, render_template, request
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
        child.name AS user_name,
        father.name AS father_name,
        mother.name AS mother_name
    FROM family_users child
    LEFT JOIN family_users father ON father.id = child.father_id
    LEFT JOIN family_users mother ON mother.id = child.mother_id
    ORDER BY child.id
"""

def setup_family_tables():
    """Создает и наполняет таблицу с отцами и матерями"""
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                # 1. Создаем таблицу
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS family_users (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(50) NOT NULL,
                        father_id INT,
                        mother_id INT,
                        FOREIGN KEY (father_id) REFERENCES family_users(id),
                        FOREIGN KEY (mother_id) REFERENCES family_users(id)
                    )
                """)

                # 2. Наполняем данными (если пусто)
                cursor.execute("SELECT COUNT(*) FROM family_users")
                if cursor.fetchone()[0] == 0:
                    # Сначала создаем людей без родителей (или с пустыми)
                    # id 1: Иван (отец), id 2: Мария (мать)
                    # id 3: Петр (сын Ивана и Марии), id 4: Анна (дочь)
                    # id 5: Алексей (сын Петра)
                    cursor.executemany(
                        "INSERT INTO family_users (id, name, father_id, mother_id) VALUES (%s, %s, %s, %s)", 
                        [
                            (1, 'Иван', None, None),      # Дед
                            (2, 'Мария', None, None),     # Бабушка
                            (3, 'Петр', 1, 2),            # Сын Ивана и Марии
                            (4, 'Анна', 1, 2),            # Дочь Ивана и Марии
                            (5, 'Алексей', 3, None)       # Сын Петра (мать неизвестна)
                        ]
                    )
                    connection.commit()
                    print("Таблица family_users (родственные связи) создана и заполнена.")
    except Error as e:
        print(f"Ошибка создания таблицы: {e}")

@app.route('/')
def index():
    setup_family_tables()
    
    result = []
    columns = []
    error_msg = None

    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(SQL_QUERY)
                result = cursor.fetchall()
                
                if cursor.description:
                    columns = [col[0] for col in cursor.description]
                
                print("\n--- Пользователи с отцами и матерями ---")
                for row in result:
                    print(row)

    except Error as e:
        error_msg = str(e)
        print(f"Ошибка: {e}")

    return render_template(
        'index.html', 
        query=SQL_QUERY.strip(),
        users=result, 
        columns=columns,
        error=error_msg
    )

if __name__ == '__main__':
    app.run(debug=True)