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
                CREATE TABLE IF NOT EXISTS family_users (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL,
                    father_id INT NULL,
                    mother_id INT NULL,
                    FOREIGN KEY (father_id) REFERENCES family_users(id),
                    FOREIGN KEY (mother_id) REFERENCES family_users(id)
                )
            """)
            connection.commit()
except Error as e:
    print(e)