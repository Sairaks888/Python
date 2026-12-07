from flask import Flask, render_template, request
from mysql.connector import connect, Error

app = Flask(__name__)

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'test',
}

TASKS = {
    'all': ('Все пользователи', 'SELECT * FROM users'),
    
    # Задание 1: Самый старший юзер
    'task1': ('№1: Самый старший юзер (MAX age)', 
              'SELECT * FROM users WHERE age = (SELECT MAX(age) FROM users)'),
              
    # Задание 2: Юзер с самой высокой зарплатой
    'task2': ('№2: Юзер с самой высокой ЗП (MAX salary)', 
              'SELECT * FROM users WHERE salary = (SELECT MAX(salary) FROM users)'),
              
    # Задание 3: Юзеры с минимальной и максимальной зарплатой
    'task3': ('№3: Юзеры с мин. и макс. ЗП', 
              'SELECT * FROM users WHERE salary = (SELECT MIN(salary) FROM users) OR salary = (SELECT MAX(salary) FROM users)'),
}

def seed_data_if_empty():
    """Восстанавливает данные, если таблица пуста."""
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT COUNT(*) FROM users")
                if cursor.fetchone()[0] == 0:
                    cursor.execute("TRUNCATE TABLE users")
                    query = "INSERT INTO users (id, name, age, salary) VALUES (%s, %s, %s, %s)"
                    data = [
                        (1, 'user1', 23, 400), (2, 'user2', 25, 500),
                        (3, 'user3', 23, 500), (4, 'user4', 30, 900),
                        (5, 'user5', 27, 500), (6, 'user6', 28, 900)
                    ]
                    cursor.executemany(query, data)
                    connection.commit()
                    print("База была пуста, данные восстановлены.")
    except Error as e:
        print(f"Ошибка при восстановлении (проверьте, запущен ли MySQL): {e}")

@app.route('/')
def index():
    seed_data_if_empty()
    selected_task = request.args.get('task', 'all')
    task_name, query = TASKS.get(selected_task, TASKS['all'])
    
    result = []
    columns = []
    error_msg = None

    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                
                if cursor.description:
                    columns = [col[0] for col in cursor.description]
                
                # Вывод в консоль
                print(f"\n--- {task_name} ---")
                print(f"SQL: {query}")
                for row in result:
                    print(row)

    except Error as e:
        error_msg = str(e)
        print(f"Ошибка: {e}")

    return render_template(
        'index.html', 
        tasks=TASKS, 
        selected_task=selected_task,
        task_name=task_name,
        query=query,
        users=result, 
        columns=columns,
        error=error_msg
    )

if __name__ == '__main__':
    app.run(debug=True)