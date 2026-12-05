from flask import Flask, render_template, flash
from mysql.connector import connect, Error

app = Flask(__name__)
app.secret_key = 'secret'


DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
}


def setup_database():
    """
    Эта функция делает всю подготовительную работу:
    1. Подключается к серверу.
    2. Создает БД `test` (если нет).
    3. Создает таблицу `users` и заполняет её, если она пуста.
    """
    try:
       
        with connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                cursor.execute("CREATE DATABASE IF NOT EXISTS test")
            
            
            connection.database = 'test'
            
            with connection.cursor() as cursor:
             
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS users (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(50),
                        age INT,
                        salary INT
                    )
                """)
                
                
                cursor.execute("SELECT COUNT(*) FROM users")
                count = cursor.fetchone()[0]
                
             
                if count == 0:
                    insert_query = "INSERT INTO users (name, age, salary) VALUES (%s, %s, %s)"
                    users_data = [
                        ('user1', 23, 400),
                        ('user2', 25, 500),
                        ('user3', 23, 500),
                        ('user4', 30, 900),
                        ('user5', 27, 500),
                        ('user6', 28, 900)
                    ]
                    cursor.executemany(insert_query, users_data)
                    connection.commit()
                    print(" База данных и таблица созданы, данные добавлены!")
                else:
                    print(" База данных уже существует.")
                    
    except Error as e:
        print(f" Ошибка при подключении или создании БД: {e}")


@app.route('/')
def index():
    """Главная страница: проверка соединения (Задание №1) и вывод данных"""
    connection_status = "Не подключено"
    users = []
    
    try:

        with connect(**DB_CONFIG, database='test') as connection:
  
            connection_status = str(connection)
            
          
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM users")
                users = cursor.fetchall()
                
    except Error as e:
        connection_status = f"Ошибка: {e}"
        
    return render_template('index.html', status=connection_status, users=users)


if __name__ == '__main__':
    print("Проверка подключения к MySQL...")
    setup_database()
    
    app.run(debug=True)