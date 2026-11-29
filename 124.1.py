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
                CREATE TABLE IF NOT EXISTS subcategories (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL,
                    category_id INT,
                    FOREIGN KEY (category_id) REFERENCES categories(id)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL,
                    price INT,
                    quantity INT,
                    subcategory_id INT,
                    FOREIGN KEY (subcategory_id) REFERENCES subcategories(id)
                )
            """)
            connection.commit()
except Error as e:
    print(e)