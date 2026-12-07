from flask import Flask, render_template
from mysql.connector import connect, Error

app = Flask(__name__)

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'test',
}

# SQL-запрос с двойным джойном одной и той же таблицы
SQL_QUERY = """
    SELECT 
        child.name AS user_name,
        fathers.name AS father_name,
        mothers.name AS mother_name
    FROM family_tree_users child
    LEFT JOIN family_tree_users fathers ON fathers.id = child.father_id
    LEFT JOIN family_tree_users mothers ON mothers.id = child.mother_id
    ORDER BY child.id
"""

def setup_double_join_tables():
    """Создает и наполняет таблицу для демонстрации"""
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                # Создаем таблицу
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS family_tree_users (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(50) NOT NULL,
                        father_id INT,
                        mother_id INT,
                        FOREIGN KEY (father_id) REFERENCES family_tree_users(id),
                        FOREIGN KEY (mother_id) REFERENCES family_tree_users(id)
                    )
                """)

                # Наполняем данными (если пусто)
                cursor.execute("SELECT COUNT(*) FROM family_tree_users")
                if cursor.fetchone()[0] == 0:
                    cursor.executemany(
                        "INSERT INTO family_tree_users (id, name, father_id, mother_id) VALUES (%s, %s, %s, %s)", 
                        [
                            (1, 'Александр', None, None),  # Дед
                            (2, 'Елена', None, None),      # Бабушка
                            (3, 'Сергей', 1, 2),           # Сын Александра и Елены
                            (4, 'Ольга', 1, 2),            # Дочь Александра и Елены
                            (5, 'Дмитрий', 3, None)        # Сын Сергея (мать неизвестна)
                        ]
                    )
                    connection.commit()
                    print("Таблица family_tree_users создана и заполнена.")
    except Error as e:
        print(f"Ошибка создания таблицы: {e}")

@app.route('/')
def index():
    setup_double_join_tables()
    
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
                
                print("\n--- Результат двойного JOIN ---")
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