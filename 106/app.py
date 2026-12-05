from flask import Flask, render_template, request
from mysql.connector import connect, Error

app = Flask(__name__)

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',      # Укажите ваш пароль от MySQL
    'database': 'test',
}

TASKS = {
    'all': ('Все пользователи (fetchall)', 'SELECT * FROM users', 'all'),
    
    # --- Задания на логические операции (fetchall) ---
    'task1': ('Задание 1: Возраст от 25', 'SELECT * FROM users WHERE age > 25', 'all'),
    'task2': ('Задание 2: Возраст меньше 30 и с зарплатой более 500 > 500', 'SELECT * FROM users WHERE age < 30 AND salary > 500', 'one'),
}

@app.route('/')
def index():
    selected_task = request.args.get('task', 'all')
    
    # Достаем название, SQL-запрос и тип (all или one)
    task_name, query, fetch_type = TASKS.get(selected_task, TASKS['all'])
    
    result = None
    error_msg = None

    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query)
                
                if fetch_type == 'one':
                    # ИСПОЛЬЗУЕМ fetchone()
                    result = cursor.fetchone()
                    print(f"\n--- {task_name} (fetchone) ---")
                    print(f"SQL: {query}")
                    print(result)
                else:
                    # ИСПОЛЬЗУЕМ fetchall()
                    result = cursor.fetchall()
                    print(f"\n--- {task_name} (fetchall) ---")
                    print(f"SQL: {query}")
                    for row in result:
                        print(row)
                
                if not result:
                    print("(нет записей)")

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
        is_one=(fetch_type == 'one'),
        error=error_msg
    )

if __name__ == '__main__':
    app.run(debug=True)