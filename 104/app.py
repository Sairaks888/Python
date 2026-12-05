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
    'task1': ('Задание 1: id = 3', 'SELECT * FROM users WHERE id = 3'),
    'task2': ('Задание 2: salary = 900', 'SELECT * FROM users WHERE salary = 900'),
    'task3': ('Задание 3: age = 23', 'SELECT * FROM users WHERE age = 23'),
    'task4': ('Задание 4: salary > 400', 'SELECT * FROM users WHERE salary > 400'),
    'task5': ('Задание 5: salary >= 500', 'SELECT * FROM users WHERE salary >= 500'),
    'task6': ('Задание 6: salary != 500', 'SELECT * FROM users WHERE salary != 500'),
    'task7': ('Задание 7: salary <= 500', 'SELECT * FROM users WHERE salary <= 500'),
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
                
                print(f"\n {task_name} ")
                print(f"SQL: {query}")
                for row in result:
                    print(row)
                if not result:
                    print("")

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