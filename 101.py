from mysql.connector import connect, Error
try:
    with connect(
        host="localhost",
        user="root",
        password="",         
        database="test",    
    ) as connection:
        print(connection)
except Error as e:
    print(e)