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
                CREATE TABLE IF NOT EXISTS forum_users (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS forum_categories (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS topics (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    title VARCHAR(255) NOT NULL,
                    category_id INT,
                    user_id INT,
                    FOREIGN KEY (category_id) REFERENCES forum_categories(id),
                    FOREIGN KEY (user_id) REFERENCES forum_users(id)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS posts (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    text TEXT,
                    topic_id INT,
                    user_id INT,
                    FOREIGN KEY (topic_id) REFERENCES topics(id),
                    FOREIGN KEY (user_id) REFERENCES forum_users(id)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS forum_messages (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    from_id INT,
                    to_id INT,
                    text TEXT,
                    FOREIGN KEY (from_id) REFERENCES forum_users(id),
                    FOREIGN KEY (to_id) REFERENCES forum_users(id)
                )
            """)
            connection.commit()
except Error as e:
    print(e)