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
                CREATE TABLE IF NOT EXISTS msg_users (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    from_id INT,
                    to_id INT,
                    text TEXT,
                    FOREIGN KEY (from_id) REFERENCES msg_users(id),
                    FOREIGN KEY (to_id) REFERENCES msg_users(id)
                )
            """)
            connection.commit()
except Error as e:
    print(e)