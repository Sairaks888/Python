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
                CREATE TABLE IF NOT EXISTS seas (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS rivers (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL,
                    sea_id INT NULL,
                    parent_id INT NULL,
                    FOREIGN KEY (sea_id) REFERENCES seas(id),
                    FOREIGN KEY (parent_id) REFERENCES rivers(id)
                )
            """)
            connection.commit()
except Error as e:
    print(e)