import mysql.connector
from mysql.connector import Error


def get_db_connection():

    try:

        connection = mysql.connector.connect(

            host="localhost",

            user="root",

            password="",

            database="mawdood_arithmetic"

        )

        if connection.is_connected():

            return connection

    except Error as error:

        print(
            f"MySQL connection error: {error}"
        )

        return None