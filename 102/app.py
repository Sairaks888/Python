from flask import Flask, render_template
from mysql.connector import connect, Error

app = Flask(__name__)

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',     
    'database': 'test',
}

@app.route('/')
def index():
    result = []
    error_msg = None

    try:
        with connect(**DB_CONFIG) as connection:
            query = "SELECT * FROM users"
            
            with connection.cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                
                for row in result:
                    print(row)
                print("--------------------")

    except Error as e:
        error_msg = str(e)
        print(f"Ошибка: {e}")

    return render_template('index.html', users=result, error=error_msg)

if __name__ == '__main__':
    app.run(debug=True)