# create_db.py
import sqlite3
import os

def initialize_database():
    print("⚡ Connecting to local system data storage engine...")
    
    # This line automatically creates a file named 'optivion.db' if it doesn't exist
    connection = sqlite3.connect("optivion.db")
    cursor = connection.cursor()
    
    print("🔨 Compiling structural database schemas...")

    # 1. Create the Manager Credentials Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS manager_credentials (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        temp_code TEXT,
        code_expires_at TEXT
    );
    """)

    # 2. Create the Transport Cards Table (Manager Administration Desk)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transport_cards (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        driver_name_as_per_aadhar TEXT NOT NULL,
        vehicle_number TEXT UNIQUE NOT NULL,
        state TEXT NOT NULL,
        age INTEGER NOT NULL,
        mobile_number TEXT NOT NULL,
        truck_status TEXT DEFAULT 'Available',
        current_lat REAL DEFAULT 22.5726,
        current_lon REAL DEFAULT 88.3639
    );
    """)

    # 3. Seed Mock Admin Data so you can actually log in right away
    try:
        cursor.execute("""
        INSERT INTO manager_credentials (username, email) 
        VALUES ('admin', 'nakulsharma.nk2006@gmail.com');
        """)
        print("✓ Default system administrator profile registered safely.")
    except sqlite3.IntegrityError:
        # Prevents throwing an error if the user already exists
        print("i Note: Default system administrator profile already configured.")

    # Commit the tables down to disk space and close connection channel
    connection.commit()
    connection.close()
    print("🏁 SQL Local Environment Build completed successfully! 'optivion.db' file is active.")

if __name__ == "__main__":
    initialize_database()