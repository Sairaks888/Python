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
                CREATE TABLE IF NOT EXISTS sn_users (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS friends (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    user_id INT,
                    friend_id INT,
                    FOREIGN KEY (user_id) REFERENCES sn_users(id),
                    FOREIGN KEY (friend_id) REFERENCES sn_users(id)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS wall_posts (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    user_id INT,
                    text TEXT,
                    FOREIGN KEY (user_id) REFERENCES sn_users(id)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS comments (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    post_id INT,
                    user_id INT,
                    text TEXT,
                    FOREIGN KEY (post_id) REFERENCES wall_posts(id),
                    FOREIGN KEY (user_id) REFERENCES sn_users(id)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS sn_messages (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    from_id INT,
                    to_id INT,
                    text TEXT,
                    FOREIGN KEY (from_id) REFERENCES sn_users(id),
                    FOREIGN KEY (to_id) REFERENCES sn_users(id)
                )
            """)
            connection.commit()
except Error as e:
    print(e)