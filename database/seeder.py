# database/seeder.py
import bcrypt
from database.database import Database

class Seeder:
    def __init__(self):
        self.db = Database()

    def seed(self):
        # --- Create tables ---
       

        # Users table
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(255) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL
            )
        """)

        # Students table
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                course VARCHAR(255) NOT NULL,
                mobile VARCHAR(20) NOT NULL
            )
        """)


        # --- Check if default user exists ---

        cursor = self.db.execute("SELECT COUNT(*) FROM users")
        row = cursor.fetchone()
        
        print(row)

        if row and row[0] == 0:
            username = "admin"
            password = "admin123"
            password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

            insert_cursor = self.db.cursor()
            insert_cursor.execute(
                "INSERT INTO users (username, password) VALUES (%s, %s)",
                (username, password_hash)
            )
            insert_cursor.close()

            print(f"✅ Seeded default user: {username}/{password}")
        else:
            print("ℹ️ Users already exist. Skipping seeding.")

# --- Test Seeder standalone ---
if __name__ == "__main__":
    Seeder().seed()
