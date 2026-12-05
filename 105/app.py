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
    

    'task1': ('Задание 1: Возраст от 25 до 28', 'SELECT * FROM users WHERE age > 25 AND age <= 28'),
    'task2': ('Задание 2: Юзер user1', "SELECT * FROM users WHERE name = 'user1'"),
    'task3': ('Задание 3: Юзеры user1 и user2', "SELECT * FROM users WHERE name = 'user1' OR name = 'user2'"),
    'task4': ('Задание 4: Все, кроме user3', "SELECT * FROM users WHERE name != 'user3'"),
    'task5': ('Задание 5: Возраст 27 или зарплата 1000', 'SELECT * FROM users WHERE age = 27 OR salary = 1000'),
    'task6': ('Задание 6: Возраст 27 или зарплата не равна 400', 'SELECT * FROM users WHERE age = 27 OR salary != 400'),
    'task7': ('Задание 7: Возраст от 23 до 26 или зарплата 1000', 'SELECT * FROM users WHERE (age >= 23 AND age < 27) OR salary = 1000'),
    'task8': ('Задание 8: Возраст от 23 до 27 или зарплата от 400 до 1000', 'SELECT * FROM users WHERE (age >= 23 AND age <= 27) OR (salary >= 400 AND salary <= 1000)'),
}

@app.route('/')
def index():
    selected_task = request.args.get('task', 'all')
    task_name, query = TASKS.get(selected_task, TASKS['all'])
    
    result = []
    error_msg = None

    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                
                
                print(f"\n--- {task_name} ---")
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
        error=error_msg
    )

if __name__ == '__main__':
    app.run(debug=True)