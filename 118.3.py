from mysql.connector import connect, Error
try:
    with connect(
        host="localhost",
        user="root",
        password="",
        database="test",
    ) as connection:
        query = "SELECT SUM(salary) FROM users WHERE age>=25"
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(query)
            result = cursor.fetchone()
            print(result)
except Error as e:
    print(e)