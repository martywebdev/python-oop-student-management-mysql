from database.database import Database
import bcrypt

class Seeder:
    def __init__(self, db: Database = None):
        self.db = db or Database()

    def seed(self):
        try:
            # users table
            self.db.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(255) UNIQUE NOT NULL,
                    password VARCHAR(255) NOT NULL
                )
            """)

            # students table
            self.db.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    course VARCHAR(255) NOT NULL,
                    mobile VARCHAR(255) NOT NULL
                )
            """)

            # check if users exist
            cursor = self.db.execute("SELECT COUNT(*) as count FROM users")
            row = cursor.fetchone()

            if row and row["count"] == 0:
                username = "admin"
                password = "admin123"
                password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
                self.db.execute(
                    "INSERT INTO users (username, password) VALUES (%s, %s)",
                    (username, password_hash),
                )
                print(f"✅ Seeded default user: {username}/{password}")
            else:
                print("ℹ️ Users already exist. Skipping seeding.")
        except Exception as e:
            print("Exception during seeding:", e)
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    print("Running Seeder as standalone script...")
    Seeder().seed()
