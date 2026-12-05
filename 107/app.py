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
    'all': ('Все данные', 'SELECT * FROM users'),
    
   
    'field1': ('Задание 1: ИМЯ, Возраст, Зарплата.', 'SELECT name, age, salary FROM users'),
    'field2': ('Задание 2: Зарплата больше 400 но меньше 900', 'SELECT id, name, age FROM users WHERE salary > 400 AND salary < 900'),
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
                
                
                if cursor.description:
                    columns = [col[0] for col in cursor.description]
                
                
                print(f"\n {task_name} ")
                print(f" {query}")
                print(f" {columns}")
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
        columns=columns,
        error=error_msg
    )

if __name__ == '__main__':
    app.run(debug=True)