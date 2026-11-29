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
                CREATE TABLE IF NOT EXISTS teams (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS players (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(255) NOT NULL,
                    team_id INT,
                    FOREIGN KEY (team_id) REFERENCES teams(id)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS games (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    date DATE,
                    team1_id INT,
                    team2_id INT,
                    FOREIGN KEY (team1_id) REFERENCES teams(id),
                    FOREIGN KEY (team2_id) REFERENCES teams(id)
                )
            """)
            connection.commit()
except Error as e:
    print(e)