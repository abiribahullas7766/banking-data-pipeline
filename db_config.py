import os
from dotenv import load_dotenv
import psycopg

load_dotenv()

def get_db_connection():
    return psycopg.connect(
        host=os.getenv("BANKING_DB_HOST"),
        port=os.getenv("BANKING_DB_PORT"),
        dbname=os.getenv("BANKING_DB_NAME"),
        user=os.getenv("BANKING_DB_USER"),
        password=os.getenv("BANKING_DB_PASSWORD")
    )