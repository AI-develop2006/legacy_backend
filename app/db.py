import sqlite3

def upgrade_db():
    try:
        conn = sqlite3.connect("legacy_erp.db")
        cursor = conn.cursor()
        
        # Add the email column to the existing users table
        cursor.execute("ALTER TABLE users ADD COLUMN email TEXT")
        
        conn.commit()
        print("✅ Success: 'email' column added to users table.")
    except sqlite3.OperationalError:
        print("ℹ️ Info: Column 'email' already exists or table doesn't exist.")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    upgrade_db()