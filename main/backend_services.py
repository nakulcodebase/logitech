# backend_services.py
import sqlite3
import time
import random
import smtplib
from email.mime.text import MIMEText
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()

DB_FILE = "optivion.db"
# --- SMTP SERVER CREDENTIALS ---
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT"))
SENDER_EMAIL = "YOUR_SMTP_EMAIL@gmail.com"
SENDER_PASSWORD = "YOUR_APP_PASSWORD"

def check_manager_credentials(username, email):
    """Checks if username and email match SQL rows perfectly inside optivion.db"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Run the raw SQL check statement across rows
    cursor.execute("SELECT * FROM manager_credentials WHERE username=? AND email=?;", (username, email))
    result = cursor.fetchone() # Fetch the matching record row if it exists
    conn.close()
    
    if result:
        return {"status": "success"}
    return {"status": "error", "message": "Credentials mismatch."}

def generate_and_send_smtp_code(email):
    """Generates 6-digit code, saves it to database with time limits, and fires email"""
    verification_code = f"{random.randint(100000, 999999)}"
    expiry_time = datetime.now() + timedelta(minutes=1)
    expiry_str = expiry_time.strftime("%Y-%m-%d %H:%M:%S") # Convert time object to string for SQLite storage
    
    # UPDATE THE DATABASE WITH THE NEW FRESH TOKEN KEYS
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("UPDATE manager_credentials SET temp_code=?, code_expires_at=? WHERE email=?;", (verification_code, expiry_str, email))
    conn.commit()
    conn.close()
    
    # Compile and send SMTP packet code
    msg_content = f"Your temporary 6-digit verification code is: {verification_code}\nExpires in 60 seconds."
    try:
        msg = MIMEText(msg_content, "plain")
        msg["Subject"] = "OPTIVION CORE - Secure Verification Token"
        msg["From"] = SENDER_EMAIL
        msg["To"] = email
        
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, email, msg.as_string())
        server.quit()
        
        return {"status": "success", "live_code": verification_code, "expires_at": expiry_time}
    except Exception as e:
        return {"status": "error", "message": f"SMTP Error: {str(e)}"}

def insert_transport_card(name, vehicle, state, age, mobile):
    """Inserts a freshly logged truck card row down into optivion.db workspace"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO transport_cards (driver_name_as_per_aadhar, vehicle_number, state, age, mobile_number) 
            VALUES (?, ?, ?, ?, ?);
        """, (name, vehicle, state, age, mobile))
        conn.commit()
        response = {"status": "success"}
    except sqlite3.IntegrityError:
        response = {"status": "error", "message": "Vehicle number already registered inside database matrix."}
    finally:
        conn.close()
    return response

def get_live_truck_locations():
    """Fetches all registered transport tracking matrices cards straight out from local storage"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT vehicle_number, driver_name_as_per_aadhar, truck_status FROM transport_cards;")
    rows = cursor.fetchall()
    conn.close()
    
    # Translate database rows array cleanly back into dictionary sets for front-end rendering
    fleet_list = []
    for row in rows:
        fleet_list.append({
            "plate": row[0],
            "driver": row[1],
            "location": "Dynamic Fleet Network Ingestion Track",
            "status": row[2]
        })
    return fleet_list

def verify_token_timeout(input_code, stored_code, expiry_time):
    """Validates token accuracy and enforces 1-minute expiration cutoff windows"""
    if datetime.now() > expiry_time:
        return {"status": "error", "message": "Verification failed: Token code has expired (1-min limit)."}
    if input_code == stored_code:
        return {"status": "success"}
    return {"status": "error", "message": "Verification failed: Invalid numeric code typed."}