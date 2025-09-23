import os
import sqlite3
from pathlib import Path
from dotenv import load_dotenv
import mysql.connector
load_dotenv()


class Database:
    def __init__(self):
        self.host = os.getenv("DB_HOST")
        self.user = os.getenv("DB_USER")
        self.password = ""
        self.database = os.getenv("DB_DATABASE")
        print(f"Connecting to MySQL at {self.host} with user {self.user}...")

        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=3306,
            )
            self.cursor = self.connection.cursor()
            print("✅ MySQL connection successful")

        except Exception as e:
            print("❌ Database connection failed:", e)
            raise

    def execute(self, query, params=()):
        self.cursor.execute(query, params)
        # Commit only for INSERT, UPDATE, DELETE
        if query.strip().upper().startswith(("INSERT", "UPDATE", "DELETE", "CREATE", "DROP", "ALTER")):
            self.connection.commit()
        return self.cursor


    def close(self):
        self.connection.close()
        
    def test_connection(self):
        host = os.getenv("DB_HOST", "127.0.0.1")
        port = os.getenv("DB_PORT", 3306)
        user = os.getenv("DB_USER", "root")
        password = os.getenv("DB_PASSWORD") or None  # None if blank
        database = os.getenv("DB_DATABASE")

        print(f"Connecting to MySQL at {host}:{port} with user {user}...")

        try:
            conn = mysql.connector.connect(
                host=host,
                port=port,
                user=user,
                password=password,
                database=database,
                connection_timeout=5
            )
            cursor = conn.cursor()
            cursor.execute("SELECT DATABASE();")
            db_name = cursor.fetchone()[0]
            print(f"✅ Connected successfully to database: {db_name}")
            cursor.close()
            conn.close()
        except Exception as e:
            print("❌ Connection failed:", e)
if __name__ == "__main__":
    db = Database()
    db.test_connection()