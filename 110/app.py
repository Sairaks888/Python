from flask import Flask, render_template, request, redirect, url_for, flash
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
    error_msg = None
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM users")
                users = cursor.fetchall()
    except Error as e:
        error_msg = str(e)
    return render_template('index.html', users=users, error=error_msg)


@app.route('/reset', methods=['POST'])
def reset():
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                cursor.execute("TRUNCATE TABLE users")
                query = "INSERT INTO users (id, name, age, salary) VALUES (%s, %s, %s, %s)"
                data = [
                    (1, 'user1', 23, 400), (2, 'user2', 25, 500),
                    (3, 'user3', 23, 500), (4, 'user4', 30, 900),
                    (5, 'user5', 27, 500), (6, 'user6', 28, 900)
                ]
                cursor.executemany(query, data)
                connection.commit()
        flash('Таблица восстановлена в исходное состояние.', 'success')
    except Error as e:
        flash(f'Ошибка: {e}', 'error')
    return redirect(url_for('index'))


@app.route('/task2', methods=['POST'])
def task2():
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                cursor.execute("UPDATE users SET age=35 WHERE id=4")
                connection.commit()
        flash('Задание №2 выполнено (id 4 -> 35 лет).', 'success')
    except Error as e:
        flash(f'Ошибка: {e}', 'error')
    return redirect(url_for('index'))


@app.route('/task3', methods=['POST'])
def task3():
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                cursor.execute("UPDATE users SET salary=700 WHERE salary=500")
                connection.commit()
        flash('Задание №3 выполнено (ЗП 500 -> 700).', 'success')
    except Error as e:
        flash(f'Ошибка: {e}', 'error')
    return redirect(url_for('index'))


@app.route('/task4', methods=['POST'])
def task4():
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                cursor.execute("UPDATE users SET age=23 WHERE id > 2 AND id <= 5")
                connection.commit()
        flash('Задание №4 выполнено (id 3, 4, 5 -> 23 года).', 'success')
    except Error as e:
        flash(f'Ошибка: {e}', 'error')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)