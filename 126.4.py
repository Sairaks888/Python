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
                categories.name AS category_name,
                parents.name AS parent_name,
                grandparents.name AS grandparent_name,
                great_grandparents.name AS great_grandparent_name
            FROM
                categories
            LEFT JOIN categories AS parents
                ON parents.id = categories.parent_id
            LEFT JOIN categories AS grandparents
                ON grandparents.id = parents.parent_id
            LEFT JOIN categories AS great_grandparents
                ON great_grandparents.id = grandparents.parent_id
        """
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(query)
            result = cursor.fetchall()
            for row in result:
                print(row)
except Error as e:
    print(e)