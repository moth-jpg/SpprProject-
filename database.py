
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

print("HOST:", repr(os.getenv("DB_HOST")))
print("USER:", repr(os.getenv("DB_USER")))
print("DATABASE:", repr(os.getenv("DB_NAME")))

def connect_to_database():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", "4000")),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),

            ssl_verify_cert=True,
            ssl_verify_identity=True
        )

        print("Connected to TiDB Cloud successfully!")

        return connection

    except mysql.connector.Error as error:
        print(f"Database connection failed: {error}")
        raise
