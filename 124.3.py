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
                subcategories.name AS subcategory_name,
                categories.name AS category_name
            FROM
                subcategories
            LEFT JOIN categories ON categories.id = subcategories.category_id
        """
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(query)
            result = cursor.fetchall()
            for row in result:
                print(row)
except Error as e:
    print(e)