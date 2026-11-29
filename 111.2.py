from mysql.connector import connect, Error
try:
    with connect(
        host="localhost",
        user="root",
        password="",
        database="test",
    ) as connection:
        query = "DELETE FROM users WHERE age=23"
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(query)
            connection.commit()
except Error as e:
    print(e)