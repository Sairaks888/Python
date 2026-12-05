from flask import Flask, render_template, request, redirect, url_for, flash
from mysql.connector import connect, Error

app = Flask(__name__)
app.secret_key = 'secret_key_for_flash' 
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

@app.route('/add', methods=['POST'])
def add_user():
    name = request.form.get('name')
    age = request.form.get('age')
    salary = request.form.get('salary')

    if not name or not age or not salary:
        flash('Ошибка: все поля должны быть заполнены!', 'error')
        return redirect(url_for('index'))

    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                query = "INSERT INTO users (name, age, salary) VALUES (%s, %s, %s)"
                cursor.execute(query, (name, age, salary))
                
                connection.commit()
                
        flash(f'Пользователь {name} успешно добавлен!', 'success')
    except Error as e:
        flash(f'Ошибка БД: {e}', 'error')

    return redirect(url_for('index'))

@app.route('/add_test_users', methods=['POST'])
def add_test_users():
    test_users = [
        ('user7', 26, 300),   
        ('user8', 32, 1100),  
        ('user9', 22, 350)    
    ]

    try:
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                query = "INSERT INTO users (name, age, salary) VALUES (%s, %s, %s)"
                cursor.executemany(query, test_users)
                connection.commit()
                
        flash('Все 3 тестовых пользователя (user7, user8, user9) добавлены!', 'success')
    except Error as e:
        flash(f'Ошибка БД: {e}', 'error')

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)