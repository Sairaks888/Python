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
                products.name AS product_name,
                categories.name AS category_name
            FROM
                products
            LEFT JOIN products_categories
                ON products_categories.product_id = products.id
            LEFT JOIN categories
                ON products_categories.category_id = categories.id
        """
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(query)
            result = cursor.fetchall()
            for row in result:
                print(row)
except Error as e:
    print(e)