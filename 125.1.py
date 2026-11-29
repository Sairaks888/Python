from mysql.connector import connect, Error
try:
    with connect(
        host="localhost",
        user="root",
        password="",
        database="test",
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS categories (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL,
                    price INT,
                    quantity INT
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products_categories (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    product_id INT,
                    category_id INT,
                    FOREIGN KEY (product_id) REFERENCES products(id),
                    FOREIGN KEY (category_id) REFERENCES categories(id)
                )
            """)
            connection.commit()
except Error as e:
    print(e)