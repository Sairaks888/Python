from flask import Flask, render_template, request, redirect, url_for, flash
from mysql.connector import connect, Error

app = Flask(__name__)
app.secret_key = 'secret_key'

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


@app.route('/insert_empty', methods=['POST'])
def insert_empty():
    """Задание: пытаемся добавить 'xxxx' без указания age и salary."""
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                query = "INSERT INTO users (name) VALUES ('xxxx')"
                cursor.execute(query)
                connection.commit()
        flash('Пользователь xxxx успешно добавлен (сработали значения по умолчанию)!', 'success')
    except Error as e:
        flash(f'Ошибка SQL: {e}', 'error')
    
    return redirect(url_for('index'))


@app.route('/add_defaults', methods=['POST'])
def add_defaults():
    """Вспомогательный шаг: делаем поля age и salary необязательными с дефолтными значениями."""
    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                cursor.execute("ALTER TABLE users MODIFY age INT DEFAULT 18")
                cursor.execute("ALTER TABLE users MODIFY salary INT DEFAULT 0")
                connection.commit()
        flash('Структура таблицы обновлена: поля age и salary теперь имеют значения по умолчанию (18 и 0)!', 'success')
    except Error as e:
        flash(f'Ошибка при изменении структуры: {e}', 'error')

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)