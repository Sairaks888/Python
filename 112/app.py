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
    'all': ('Все поля без изменений', 'SELECT * FROM users'),
    'task1': ('Задание 1: Переименовать salary', 'SELECT id, name, age, salary AS user_salary FROM users'),
    'task2': ('Задание 2: Переименовать name и age', 'SELECT name AS user_name, age AS user_age, salary FROM users'),
}

@app.route('/')
def index():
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
                
                # Получаем новые имена колонок после AS
                if cursor.description:
                    columns = [col[0] for col in cursor.description]
                
                # Вывод в консоль (как в уроке)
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