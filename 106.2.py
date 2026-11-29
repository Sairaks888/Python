from mysql.connector import connect, Error
try:
    with connect(
        host="localhost",
        user="root",
        password="",
        database="test",
    ) as connection:
        query = "SELECT * FROM users WHERE age<30 AND salary>500"
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(query)
            result = cursor.fetchone()
            print(result)
except Error as e:
    print(e)