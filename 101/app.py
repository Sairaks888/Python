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
    connection_status = ""
    connection_obj = None


    try:
        with connect(**DB_CONFIG) as connection:
            print("Подключение в консоль:", connection)  
            connection_status = "Успешно подключено!"
            connection_obj = str(connection)           
    except Error as e:
        connection_status = "Ошибка подключения"
        connection_obj = str(e)
        print("Ошибка:", e)

    
    return render_template(
        'index.html', 
        status=connection_status, 
        connection=connection_obj
    )

if __name__ == '__main__':
    app.run(debug=True)