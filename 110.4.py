from mysql.connector import connect, Error
try:
    with connect(
        host="localhost",
        user="root",
        password="",
        database="test",
    ) as connection:
        query = "UPDATE users SET age=23 WHERE id>2 AND id<=5"
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(query)
            connection.commit()
except Error as e:
    print(e)