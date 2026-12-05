from flask import Flask, render_template, redirect, url_for, flash
from mysql.connector import connect, Error

app = Flask(__name__)
app.secret_key = 'secret'

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'test',
}

@app.route('/')
def index():
    users = []
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM users")
                users = cursor.fetchall()
    except Error as e:
        flash(f'Ошибка подключения: {e}', 'error')
    return render_template('index.html', users=users)

@app.route('/delete/<task>')
def delete_task(task):
    queries = {
        '1': "DELETE FROM users WHERE id = 7",
        '2': "DELETE FROM users WHERE age = 23",
        '3': "DELETE FROM users WHERE id > 5 AND salary >= 900",
        '4': "DELETE FROM users"
    }
    
    if task not in queries:
        return "Неверная задача", 404

    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                cursor.execute(queries[task])
                connection.commit()
    except Error as e:
        flash(f'Ошибка: {e}', 'error')
        
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)