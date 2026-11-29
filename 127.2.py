from mysql.connector import connect, Error
try:
    with connect(
        host="localhost",
        user="root",
        password="",
        database="test",
    ) as connection:
        query = """
            SELECT
                users.name AS user_name,
                fathers.name AS father_name,
                mothers.name AS mother_name
            FROM
                users
            LEFT JOIN users AS fathers ON fathers.id = users.father_id
            LEFT JOIN users AS mothers ON mothers.id = users.mother_id
        """
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(query)
            result = cursor.fetchall()
            for row in result:
                print(row)
except Error as e:
    print(e)