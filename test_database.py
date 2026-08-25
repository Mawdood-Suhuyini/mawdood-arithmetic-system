from app.config.database import get_db_connection


connection = get_db_connection()


if connection:

    print("MYSQL CONNECTION SUCCESSFUL")

    connection.close()

else:

    print("MYSQL CONNECTION FAILED")