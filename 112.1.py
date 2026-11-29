from mysql.connector import connect, Error
try:
    with connect(
        host="localhost",
        user="root",
        password="",
        database="test",
    ) as connection:
        query = "SELECT salary AS user_salary FROM users"
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(query)
            result = cursor.fetchall()
            for row in result:
                print(row)
except Error as e:
    print(e)