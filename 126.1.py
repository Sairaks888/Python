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
                    name VARCHAR(255) NOT NULL,
                    parent_id INT NULL,
                    FOREIGN KEY (parent_id) REFERENCES categories(id)
                )
            """)
            connection.commit()
except Error as e:
    print(e)