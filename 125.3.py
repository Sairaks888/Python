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

            products_dct = {}
            for row in result:
                product_name = row["product_name"]
                category_name = row["category_name"]

                if product_name not in products_dct:
                    products_dct[product_name] = []
                if category_name is not None:
                    products_dct[product_name].append(category_name)

            print("<ul>")
            for product_name, cats in products_dct.items():
                cats_str = ", ".join(cats)
                print(f"\t<li>{product_name}: {cats_str}</li>")
            print("</ul>")
except Error as e:
    print(e)