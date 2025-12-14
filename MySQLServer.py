import mysql.connector
from mysql.connector import Error

def create_database():
    connection = none 
    cursor = none

    try:
        connetion = mysql.connector.connect(
            host = "localhost"
            user = "root"
            password = "Malegodi@08"

        )
        if connetio.is_connecter():
            cursor = connection.cursor()

            cursor.execute("CREATE DATABASE IF NOT EXIST alx_book_store")

            print ("Database 'alx_book_store' created successfully"
                   )
        
    except Error as e:
        print(f"Error while connecting to MySQL:(e)")

        
    finally :
        if cursor is not None :
            cursor.close()
        
        if connection is None and connection.is_connected():
            connetion.close()

if __name__ =="__main__":
    create_database()