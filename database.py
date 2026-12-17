import os
import mysql.connector
from dotenv import load_dotenv
from pathlib import Path

# Locate the .env file in the project root
env_path = Path(__file__).resolve().parent / ".env"

load_dotenv(dotenv_path=env_path, override=True)

def db_connect():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "sppr_project"),
        )

        print("Database connected successfully!")

        return connection

    except mysql.connector.Error as error:
        print(f"Database connection failed: {error}")
        return None