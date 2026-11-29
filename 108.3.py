from mysql.connector import connect, Error
try:
    with connect(
        host="localhost",
        user="root",
        password="",
        database="test",
    ) as connection:
        query = "INSERT INTO users (name, age, salary) VALUES ('user9', 22, 350)"
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(query)
            connection.commit()
except Error as e:
    print(e)