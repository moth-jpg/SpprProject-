
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def db_connect():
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

        print("Successfully connected to TiDB Cloud!")

        return connection

    except mysql.connector.Error as error:
        print(f"TiDB connection error: {error}")
        raise
