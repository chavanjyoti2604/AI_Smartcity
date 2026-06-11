# database/supabase_client.py
import os
import datetime
import sqlite3
import uuid
from supabase import create_client, Client
from config import Config
from werkzeug.utils import secure_filename

# Initialize Supabase Client
if not Config.SUPABASE_URL or not Config.SUPABASE_KEY:
    raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set in environment variables.")

supabase: Client = create_client(Config.SUPABASE_URL, Config.SUPABASE_KEY)

# ==========================================
# LOCAL SQLITE FALLBACK CONFIG & UTILITIES
# ==========================================
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'smart_city.db')
USE_LOCAL_SQLITE = False

def get_sqlite_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def query_sqlite(query, params=(), one=False):
    conn = get_sqlite_conn()
    cursor = conn.cursor()
    cursor.execute(query, params)
    rv = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return (rv[0] if rv else None) if one else rv

def execute_sqlite(query, params=()):
    conn = get_sqlite_conn()
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    conn.close()

def init_sqlite_db():
    conn = get_sqlite_conn()
    cursor = conn.cursor()
    
    # 1. Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL DEFAULT 'citizen',
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    );
    """)
    
    # 2. Traffic Data Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS traffic_data (
        id TEXT PRIMARY KEY,
        location TEXT NOT NULL,
        vehicle_count INTEGER NOT NULL,
        avg_speed REAL NOT NULL,
        congestion_level TEXT NOT NULL,
        timestamp TEXT DEFAULT CURRENT_TIMESTAMP
    );
    """)
    
    # 3. Pollution Data Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pollution_data (
        id TEXT PRIMARY KEY,
        location TEXT NOT NULL,
        aqi INTEGER NOT NULL,
        pm25 REAL NOT NULL,
        pm10 REAL NOT NULL,
        co2 REAL NOT NULL,
        noise_level REAL NOT NULL,
        timestamp TEXT DEFAULT CURRENT_TIMESTAMP
    );
    """)
    
    # 4. Service Data Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS service_data (
        id TEXT PRIMARY KEY,
        service_name TEXT NOT NULL,
        location TEXT NOT NULL,
        status TEXT NOT NULL,
        response_time REAL NOT NULL,
        issue_count INTEGER NOT NULL,
        timestamp TEXT DEFAULT CURRENT_TIMESTAMP
    );
    """)
    
    # 5. Citizen Reports Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS citizen_reports (
        id TEXT PRIMARY KEY,
        user_id TEXT,
        issue_type TEXT NOT NULL,
        description TEXT,
        location TEXT NOT NULL,
        image_url TEXT,
        status TEXT NOT NULL DEFAULT 'Pending',
        timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
    );
    """)
    
    # Seed Initial Users if empty
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("""
        INSERT INTO users (id, name, email, password_hash, role) VALUES (?, ?, ?, ?, ?)
        """, [
            ('a1a1a1a1-a1a1-a1a1-a1a1-a1a1a1a1a1a1', 'Super Admin', 'admin@smartcity.gov', 'scrypt:32768:8:1$u7h7mZ4c83N0S528$867290bc5beed0fae929729ff70a0b22a0ecf445389659b85a3c9b7ea5779c1626ebc8c7c98076595ee48fe05d6cb4f2c0fc8d172e26487e35bdfb676f2bc8de', 'admin'),
            ('b2b2b2b2-b2b2-b2b2-b2b2-b2b2b2b2b2b2', 'Officer John', 'officer@smartcity.gov', 'scrypt:32768:8:1$u7h7mZ4c83N0S528$c3d1f11c81ef407a514d3cc8cb7387d853e8529ce1121d5a86a6058e39dbb7d2cd807865cbb68595aee4b1509bc7373f7c469f3fe2b9f36f6d0f7c2ac64bc1ba', 'officer'),
            ('c3c3c3c3-c3c3-c3c3-c3c3-c3c3c3c3c3c3', 'Jane Citizen', 'jane@gmail.com', 'scrypt:32768:8:1$u7h7mZ4c83N0S528$073539e6a9ee86dc63d4db5cdcb17f698e6ec29a7b973c1c905391c496cbb22f87ee2617f6424e6de83d95cf350ee979c5040ebde249bf5cc22c67ad3a8fe99c', 'citizen')
        ])
        
    # Seed Traffic Data if empty
    cursor.execute("SELECT COUNT(*) FROM traffic_data")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("""
        INSERT INTO traffic_data (id, location, vehicle_count, avg_speed, congestion_level, timestamp) 
        VALUES (?, ?, ?, ?, ?, strftime('%Y-%m-%dT%H:%M:%S', 'now', ?))
        """, [
            (str(uuid.uuid4()), 'Downtown Broadway & 5th Ave', 145, 12.5, 'High', '-1 hour'),
            (str(uuid.uuid4()), 'Downtown Broadway & 5th Ave', 160, 9.2, 'High', '-2 hours'),
            (str(uuid.uuid4()), 'Downtown Broadway & 5th Ave', 85, 25.0, 'Medium', '-3 hours'),
            (str(uuid.uuid4()), 'Uptown Expressway Exit 4', 210, 18.0, 'High', '-30 minutes'),
            (str(uuid.uuid4()), 'Uptown Expressway Exit 4', 90, 45.5, 'Low', '-4 hours'),
            (str(uuid.uuid4()), 'Westside Ring Road Sector 2', 45, 55.2, 'Low', '-1 hour'),
            (str(uuid.uuid4()), 'Westside Ring Road Sector 2', 55, 52.0, 'Low', '-5 hours'),
            (str(uuid.uuid4()), 'East Bridge Link', 185, 15.4, 'High', '-1 hour'),
            (str(uuid.uuid4()), 'East Bridge Link', 130, 22.1, 'Medium', '-6 hours'),
            (str(uuid.uuid4()), 'Financial District Central Sub', 190, 8.5, 'High', '-15 minutes'),
            (str(uuid.uuid4()), 'Financial District Central Sub', 70, 30.0, 'Medium', '-8 hours'),
            (str(uuid.uuid4()), 'Industrial Park Flyover', 120, 28.5, 'Medium', '-2 hours'),
            (str(uuid.uuid4()), 'Industrial Park Flyover', 65, 42.0, 'Low', '-10 hours'),
            (str(uuid.uuid4()), 'North Suburbs Access Rd', 40, 48.0, 'Low', '-12 hours'),
            (str(uuid.uuid4()), 'North Suburbs Access Rd', 55, 43.2, 'Low', '-24 hours')
        ])
        
    # Seed Pollution Data if empty
    cursor.execute("SELECT COUNT(*) FROM pollution_data")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("""
        INSERT INTO pollution_data (id, location, aqi, pm25, pm10, co2, noise_level, timestamp) 
        VALUES (?, ?, ?, ?, ?, ?, ?, strftime('%Y-%m-%dT%H:%M:%S', 'now', ?))
        """, [
            (str(uuid.uuid4()), 'Industrial Park Sector A', 165, 82.5, 120.4, 620.5, 78.5, '-1 hour'),
            (str(uuid.uuid4()), 'Industrial Park Sector A', 178, 91.2, 132.0, 650.1, 80.2, '-2 hours'),
            (str(uuid.uuid4()), 'Downtown Broadway & 5th Ave', 110, 38.2, 55.4, 480.2, 72.1, '-1 hour'),
            (str(uuid.uuid4()), 'Downtown Broadway & 5th Ave', 135, 48.5, 72.1, 510.4, 75.0, '-4 hours'),
            (str(uuid.uuid4()), 'Westside Ring Road Sector 2', 95, 32.1, 45.0, 420.5, 68.4, '-2 hours'),
            (str(uuid.uuid4()), 'Financial District Central Sub', 125, 45.0, 68.2, 495.0, 74.5, '-3 hours'),
            (str(uuid.uuid4()), 'Uptown Residential Area', 52, 12.4, 20.1, 350.2, 55.2, '-1 hour'),
            (str(uuid.uuid4()), 'Uptown Residential Area', 48, 10.5, 18.2, 345.8, 52.0, '-5 hours'),
            (str(uuid.uuid4()), 'East Bridge Link', 105, 36.5, 52.0, 460.2, 71.2, '-30 minutes'),
            (str(uuid.uuid4()), 'North Suburbs Parkside', 42, 9.2, 15.0, 330.4, 48.5, '-2 hours'),
            (str(uuid.uuid4()), 'North Suburbs Parkside', 38, 8.0, 12.5, 325.0, 47.0, '-10 hours'),
            (str(uuid.uuid4()), 'Waterfront Marina Blvd', 65, 18.5, 28.4, 380.0, 60.1, '-4 hours'),
            (str(uuid.uuid4()), 'Waterfront Marina Blvd', 70, 21.2, 32.0, 392.5, 62.5, '-8 hours'),
            (str(uuid.uuid4()), 'City Center Square', 120, 42.8, 64.0, 488.2, 73.0, '-1 hour'),
            (str(uuid.uuid4()), 'City Center Square', 142, 53.0, 78.5, 520.1, 76.5, '-5 hours')
        ])

    # Seed Service Data if empty
    cursor.execute("SELECT COUNT(*) FROM service_data")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("""
        INSERT INTO service_data (id, service_name, location, status, response_time, issue_count) VALUES (?, ?, ?, ?, ?, ?)
        """, [
            (str(uuid.uuid4()), 'Water Supply', 'Downtown Broadway & 5th Ave', 'Operational', 1.2, 0),
            (str(uuid.uuid4()), 'Water Supply', 'Industrial Park Sector A', 'Operational', 2.8, 1),
            (str(uuid.uuid4()), 'Water Supply', 'Westside Ring Road Sector 2', 'Maintenance', 4.5, 3),
            (str(uuid.uuid4()), 'Electricity', 'Financial District Central Sub', 'Operational', 0.8, 0),
            (str(uuid.uuid4()), 'Electricity', 'Uptown Residential Area', 'Outage', 3.2, 5),
            (str(uuid.uuid4()), 'Electricity', 'North Suburbs Access Rd', 'Operational', 1.5, 1),
            (str(uuid.uuid4()), 'Waste Management', 'City Center Square', 'Under Repair', 6.0, 4),
            (str(uuid.uuid4()), 'Waste Management', 'Uptown Residential Area', 'Operational', 2.0, 1),
            (str(uuid.uuid4()), 'Waste Management', 'Industrial Park Sector A', 'Operational', 3.5, 2),
            (str(uuid.uuid4()), 'Road Maintenance', 'Downtown Broadway & 5th Ave', 'Operational', 24.0, 0),
            (str(uuid.uuid4()), 'Road Maintenance', 'Uptown Expressway Exit 4', 'Under Repair', 18.5, 6),
            (str(uuid.uuid4()), 'Road Maintenance', 'East Bridge Link', 'Maintenance', 12.0, 2)
        ])

    # Seed Citizen Reports if empty
    cursor.execute("SELECT COUNT(*) FROM citizen_reports")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("""
        INSERT INTO citizen_reports (id, user_id, issue_type, description, location, image_url, status, timestamp) 
        VALUES (?, ?, ?, ?, ?, ?, ?, strftime('%Y-%m-%dT%H:%M:%S', 'now', ?))
        """, [
            (str(uuid.uuid4()), 'c3c3c3c3-c3c3-c3c3-c3c3-c3c3c3c3c3c3', 'Pothole Report', 'Huge pothole in the middle lane causing cars to swerve dangerously.', '40.7128,-74.0060,Downtown Broadway & 5th Ave', '/static/images/pothole_sample.jpg', 'Pending', '-2 hours'),
            (str(uuid.uuid4()), 'c3c3c3c3-c3c3-c3c3-c3c3-c3c3c3c3c3c3', 'Street Light Failure', 'Entire street light segment is dark since Monday. Very unsafe at night.', '40.7250,-74.0100,Westside Ring Road Sector 2', '/static/images/dark_street.jpg', 'In Progress', '-1 day'),
            (str(uuid.uuid4()), 'c3c3c3c3-c3c3-c3c3-c3c3-c3c3c3c3c3c3', 'Garbage Issue', 'Trash cans overflowing, waste spilling onto the sidewalk and attracting rodents.', '40.7180,-73.9980,City Center Square', '/static/images/overflowing_trash.jpg', 'Resolved', '-3 days'),
            (str(uuid.uuid4()), 'c3c3c3c3-c3c3-c3c3-c3c3-c3c3c3c3c3c3', 'Water Leakage', 'Clean water has been gushing from the cracked pipe on the side of the road.', '40.7060,-74.0150,Financial District Central Sub', '/static/images/water_leak.jpg', 'Pending', '-5 hours'),
            (str(uuid.uuid4()), 'c3c3c3c3-c3c3-c3c3-c3c3-c3c3c3c3c3c3', 'Traffic Violations', 'Delivery trucks parking double, blocking the active lane and creating a gridlock.', '40.7300,-73.9900,East Bridge Link', None, 'In Progress', '-8 hours')
        ])
        
    conn.commit()
    conn.close()

# Verify Supabase schema on module load
try:
    # Check users table structure and traffic_data
    supabase.table("users").select("password_hash").limit(1).execute()
    supabase.table("traffic_data").select("*").limit(1).execute()
    print("[Supabase DB] Table connectivity verified. Operating in remote cloud database mode.")
except Exception as e:
    print(f"[Supabase DB Notice] Cloud database table checks failed or columns are missing: {e}")
    print("[Fallback] Activating local SQLite database mode.")
    USE_LOCAL_SQLITE = True
    init_sqlite_db()

# ==========================================
# 1. USER AUTHENTICATION QUERIES
# ==========================================
def get_user_by_email(email):
    if USE_LOCAL_SQLITE:
        return query_sqlite("SELECT * FROM users WHERE lower(email) = ?", (email.strip().lower(),), one=True)
    try:
        response = supabase.table("users").select("*").eq("email", email.strip().lower()).execute()
        if response.data and len(response.data) > 0:
            return response.data[0]
        return None
    except Exception as e:
        print(f"[Supabase DB Error] get_user_by_email: {e}")
        return None

def get_user_by_id(user_id):
    if USE_LOCAL_SQLITE:
        return query_sqlite("SELECT * FROM users WHERE id = ?", (user_id,), one=True)
    try:
        response = supabase.table("users").select("*").eq("id", user_id).execute()
        if response.data and len(response.data) > 0:
            return response.data[0]
        return None
    except Exception as e:
        print(f"[Supabase DB Error] get_user_by_id: {e}")
        return None

def create_user(name, email, password_hash, role="citizen"):
    if USE_LOCAL_SQLITE:
        user_id = str(uuid.uuid4())
        try:
            execute_sqlite(
                "INSERT INTO users (id, name, email, password_hash, role) VALUES (?, ?, ?, ?, ?)",
                (user_id, name.strip(), email.strip().lower(), password_hash, role)
            )
            return {"id": user_id, "name": name.strip(), "email": email.strip().lower(), "role": role}
        except Exception as e:
            print(f"[SQLite DB Error] create_user: {e}")
            return None
    try:
        data = {
            "name": name.strip(),
            "email": email.strip().lower(),
            "password_hash": password_hash,
            "role": role
        }
        response = supabase.table("users").insert(data).execute()
        if response.data and len(response.data) > 0:
            return response.data[0]
        return None
    except Exception as e:
        print(f"[Supabase DB Error] create_user: {e}")
        return None

# ==========================================
# 2. TRAFFIC MONITORING QUERIES
# ==========================================
def get_all_traffic_data():
    if USE_LOCAL_SQLITE:
        return query_sqlite("SELECT * FROM traffic_data ORDER BY timestamp DESC")
    try:
        response = supabase.table("traffic_data").select("*").order("timestamp", desc=True).execute()
        return response.data or []
    except Exception as e:
        print(f"[Supabase DB Error] get_all_traffic_data: {e}")
        return []

def add_traffic_data(location, vehicle_count, avg_speed, congestion_level, timestamp=None):
    if USE_LOCAL_SQLITE:
        record_id = str(uuid.uuid4())
        ts = timestamp if timestamp else datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S')
        try:
            execute_sqlite(
                "INSERT INTO traffic_data (id, location, vehicle_count, avg_speed, congestion_level, timestamp) VALUES (?, ?, ?, ?, ?, ?)",
                (record_id, location.strip(), int(vehicle_count), float(avg_speed), congestion_level, ts)
            )
            return {"id": record_id, "location": location, "vehicle_count": vehicle_count, "avg_speed": avg_speed, "congestion_level": congestion_level, "timestamp": ts}
        except Exception as e:
            print(f"[SQLite DB Error] add_traffic_data: {e}")
            return None
    try:
        data = {
            "location": location.strip(),
            "vehicle_count": int(vehicle_count),
            "avg_speed": float(avg_speed),
            "congestion_level": congestion_level
        }
        if timestamp:
            data["timestamp"] = timestamp
        response = supabase.table("traffic_data").insert(data).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        print(f"[Supabase DB Error] add_traffic_data: {e}")
        return None

def update_traffic_data(record_id, location, vehicle_count, avg_speed, congestion_level, timestamp=None):
    if USE_LOCAL_SQLITE:
        try:
            if timestamp:
                execute_sqlite(
                    "UPDATE traffic_data SET location = ?, vehicle_count = ?, avg_speed = ?, congestion_level = ?, timestamp = ? WHERE id = ?",
                    (location.strip(), int(vehicle_count), float(avg_speed), congestion_level, timestamp, record_id)
                )
            else:
                execute_sqlite(
                    "UPDATE traffic_data SET location = ?, vehicle_count = ?, avg_speed = ?, congestion_level = ? WHERE id = ?",
                    (location.strip(), int(vehicle_count), float(avg_speed), congestion_level, record_id)
                )
            return {"id": record_id, "location": location, "vehicle_count": vehicle_count, "avg_speed": avg_speed, "congestion_level": congestion_level}
        except Exception as e:
            print(f"[SQLite DB Error] update_traffic_data: {e}")
            return None
    try:
        data = {
            "location": location.strip(),
            "vehicle_count": int(vehicle_count),
            "avg_speed": float(avg_speed),
            "congestion_level": congestion_level
        }
        if timestamp:
            data["timestamp"] = timestamp
        response = supabase.table("traffic_data").update(data).eq("id", record_id).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        print(f"[Supabase DB Error] update_traffic_data: {e}")
        return None

def delete_traffic_data(record_id):
    if USE_LOCAL_SQLITE:
        try:
            execute_sqlite("DELETE FROM traffic_data WHERE id = ?", (record_id,))
            return True
        except Exception as e:
            print(f"[SQLite DB Error] delete_traffic_data: {e}")
            return False
    try:
        response = supabase.table("traffic_data").delete().eq("id", record_id).execute()
        return True
    except Exception as e:
        print(f"[Supabase DB Error] delete_traffic_data: {e}")
        return False

# ==========================================
# 3. POLLUTION ANALYTICS QUERIES
# ==========================================
def get_all_pollution_data():
    if USE_LOCAL_SQLITE:
        return query_sqlite("SELECT * FROM pollution_data ORDER BY timestamp DESC")
    try:
        response = supabase.table("pollution_data").select("*").order("timestamp", desc=True).execute()
        return response.data or []
    except Exception as e:
        print(f"[Supabase DB Error] get_all_pollution_data: {e}")
        return []

def add_pollution_data(location, aqi, pm25, pm10, co2, noise_level, timestamp=None):
    if USE_LOCAL_SQLITE:
        record_id = str(uuid.uuid4())
        ts = timestamp if timestamp else datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S')
        try:
            execute_sqlite(
                "INSERT INTO pollution_data (id, location, aqi, pm25, pm10, co2, noise_level, timestamp) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (record_id, location.strip(), int(aqi), float(pm25), float(pm10), float(co2), float(noise_level), ts)
            )
            return {"id": record_id, "location": location, "aqi": aqi, "pm25": pm25, "pm10": pm10, "co2": co2, "noise_level": noise_level, "timestamp": ts}
        except Exception as e:
            print(f"[SQLite DB Error] add_pollution_data: {e}")
            return None
    try:
        data = {
            "location": location.strip(),
            "aqi": int(aqi),
            "pm25": float(pm25),
            "pm10": float(pm10),
            "co2": float(co2),
            "noise_level": float(noise_level)
        }
        if timestamp:
            data["timestamp"] = timestamp
        response = supabase.table("pollution_data").insert(data).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        print(f"[Supabase DB Error] add_pollution_data: {e}")
        return None

def update_pollution_data(record_id, location, aqi, pm25, pm10, co2, noise_level, timestamp=None):
    if USE_LOCAL_SQLITE:
        try:
            if timestamp:
                execute_sqlite(
                    "UPDATE pollution_data SET location = ?, aqi = ?, pm25 = ?, pm10 = ?, co2 = ?, noise_level = ?, timestamp = ? WHERE id = ?",
                    (location.strip(), int(aqi), float(pm25), float(pm10), float(co2), float(noise_level), timestamp, record_id)
                )
            else:
                execute_sqlite(
                    "UPDATE pollution_data SET location = ?, aqi = ?, pm25 = ?, pm10 = ?, co2 = ?, noise_level = ? WHERE id = ?",
                    (location.strip(), int(aqi), float(pm25), float(pm10), float(co2), float(noise_level), record_id)
                )
            return {"id": record_id, "location": location, "aqi": aqi, "pm25": pm25, "pm10": pm10, "co2": co2, "noise_level": noise_level}
        except Exception as e:
            print(f"[SQLite DB Error] update_pollution_data: {e}")
            return None
    try:
        data = {
            "location": location.strip(),
            "aqi": int(aqi),
            "pm25": float(pm25),
            "pm10": float(pm10),
            "co2": float(co2),
            "noise_level": float(noise_level)
        }
        if timestamp:
            data["timestamp"] = timestamp
        response = supabase.table("pollution_data").update(data).eq("id", record_id).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        print(f"[Supabase DB Error] update_pollution_data: {e}")
        return None

def delete_pollution_data(record_id):
    if USE_LOCAL_SQLITE:
        try:
            execute_sqlite("DELETE FROM pollution_data WHERE id = ?", (record_id,))
            return True
        except Exception as e:
            print(f"[SQLite DB Error] delete_pollution_data: {e}")
            return False
    try:
        response = supabase.table("pollution_data").delete().eq("id", record_id).execute()
        return True
    except Exception as e:
        print(f"[Supabase DB Error] delete_pollution_data: {e}")
        return False

# ==========================================
# 4. PUBLIC SERVICES QUERIES
# ==========================================
def get_all_service_data():
    if USE_LOCAL_SQLITE:
        return query_sqlite("SELECT * FROM service_data ORDER BY service_name ASC")
    try:
        response = supabase.table("service_data").select("*").order("service_name", desc=False).execute()
        return response.data or []
    except Exception as e:
        print(f"[Supabase DB Error] get_all_service_data: {e}")
        return []

def add_service_data(service_name, location, status, response_time, issue_count):
    if USE_LOCAL_SQLITE:
        record_id = str(uuid.uuid4())
        try:
            execute_sqlite(
                "INSERT INTO service_data (id, service_name, location, status, response_time, issue_count) VALUES (?, ?, ?, ?, ?, ?)",
                (record_id, service_name, location.strip(), status, float(response_time), int(issue_count))
            )
            return {"id": record_id, "service_name": service_name, "location": location, "status": status, "response_time": response_time, "issue_count": issue_count}
        except Exception as e:
            print(f"[SQLite DB Error] add_service_data: {e}")
            return None
    try:
        data = {
            "service_name": service_name,
            "location": location.strip(),
            "status": status,
            "response_time": float(response_time),
            "issue_count": int(issue_count)
        }
        response = supabase.table("service_data").insert(data).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        print(f"[Supabase DB Error] add_service_data: {e}")
        return None

def update_service_data(record_id, service_name, location, status, response_time, issue_count):
    if USE_LOCAL_SQLITE:
        try:
            execute_sqlite(
                "UPDATE service_data SET service_name = ?, location = ?, status = ?, response_time = ?, issue_count = ? WHERE id = ?",
                (service_name, location.strip(), status, float(response_time), int(issue_count), record_id)
            )
            return {"id": record_id, "service_name": service_name, "location": location, "status": status, "response_time": response_time, "issue_count": issue_count}
        except Exception as e:
            print(f"[SQLite DB Error] update_service_data: {e}")
            return None
    try:
        data = {
            "service_name": service_name,
            "location": location.strip(),
            "status": status,
            "response_time": float(response_time),
            "issue_count": int(issue_count)
        }
        response = supabase.table("service_data").update(data).eq("id", record_id).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        print(f"[Supabase DB Error] update_service_data: {e}")
        return None

def delete_service_data(record_id):
    if USE_LOCAL_SQLITE:
        try:
            execute_sqlite("DELETE FROM service_data WHERE id = ?", (record_id,))
            return True
        except Exception as e:
            print(f"[SQLite DB Error] delete_service_data: {e}")
            return False
    try:
        response = supabase.table("service_data").delete().eq("id", record_id).execute()
        return True
    except Exception as e:
        print(f"[Supabase DB Error] delete_service_data: {e}")
        return False

# ==========================================
# 5. CITIZEN REPORTS QUERIES & STORAGE
# ==========================================
def get_all_citizen_reports():
    if USE_LOCAL_SQLITE:
        try:
            rows = query_sqlite("""
                SELECT c.*, u.name as user_name 
                FROM citizen_reports c 
                LEFT JOIN users u ON c.user_id = u.id 
                ORDER BY c.timestamp DESC
            """)
            for row in rows:
                row['users'] = {'name': row['user_name']} if row['user_name'] else None
            return rows
        except Exception as e:
            print(f"[SQLite DB Error] get_all_citizen_reports: {e}")
            return []
    try:
        response = supabase.table("citizen_reports").select("*, users(name)").order("timestamp", desc=True).execute()
        return response.data or []
    except Exception as e:
        print(f"[Supabase DB Error] get_all_citizen_reports: {e}")
        return []

def get_citizen_reports_by_user(user_id):
    if USE_LOCAL_SQLITE:
        return query_sqlite("SELECT * FROM citizen_reports WHERE user_id = ? ORDER BY timestamp DESC", (user_id,))
    try:
        response = supabase.table("citizen_reports").select("*").eq("user_id", user_id).order("timestamp", desc=True).execute()
        return response.data or []
    except Exception as e:
        print(f"[Supabase DB Error] get_citizen_reports_by_user: {e}")
        return []

def add_citizen_report(user_id, issue_type, description, location, image_url=None, status="Pending"):
    if USE_LOCAL_SQLITE:
        record_id = str(uuid.uuid4())
        ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S')
        try:
            execute_sqlite(
                "INSERT INTO citizen_reports (id, user_id, issue_type, description, location, image_url, status, timestamp) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (record_id, user_id, issue_type, description.strip() if description else "", location.strip(), image_url, status, ts)
            )
            return {"id": record_id, "user_id": user_id, "issue_type": issue_type, "description": description, "location": location, "image_url": image_url, "status": status, "timestamp": ts}
        except Exception as e:
            print(f"[SQLite DB Error] add_citizen_report: {e}")
            return None
    try:
        data = {
            "issue_type": issue_type,
            "description": description.strip() if description else "",
            "location": location.strip(),
            "status": status
        }
        if user_id:
            data["user_id"] = user_id
        if image_url:
            data["image_url"] = image_url
            
        response = supabase.table("citizen_reports").insert(data).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        print(f"[Supabase DB Error] add_citizen_report: {e}")
        return None

def update_citizen_report_status(report_id, status):
    if USE_LOCAL_SQLITE:
        try:
            execute_sqlite("UPDATE citizen_reports SET status = ? WHERE id = ?", (status, report_id))
            return {"id": report_id, "status": status}
        except Exception as e:
            print(f"[SQLite DB Error] update_citizen_report_status: {e}")
            return None
    try:
        data = {"status": status}
        response = supabase.table("citizen_reports").update(data).eq("id", report_id).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        print(f"[Supabase DB Error] update_citizen_report_status: {e}")
        return None

def delete_citizen_report(report_id):
    if USE_LOCAL_SQLITE:
        try:
            execute_sqlite("DELETE FROM citizen_reports WHERE id = ?", (report_id,))
            return True
        except Exception as e:
            print(f"[SQLite DB Error] delete_citizen_report: {e}")
            return False
    try:
        response = supabase.table("citizen_reports").delete().eq("id", report_id).execute()
        return True
    except Exception as e:
        print(f"[Supabase DB Error] delete_citizen_report: {e}")
        return False

# Helper for image upload with fallback to local server directory
def upload_image_to_supabase_or_local(file_obj, filename_prefix="report"):
    if not file_obj:
        return None
        
    filename = secure_filename(f"{filename_prefix}_{int(datetime.datetime.now().timestamp())}_{file_obj.filename}")
    
    # Try Supabase Storage Upload
    try:
        if USE_LOCAL_SQLITE:
            raise Exception("SQLite Fallback Mode Enabled: Skipping Supabase upload.")
            
        # Check if bucket exists, or try to create it
        bucket_name = "citizen-reports"
        try:
            # Check if bucket exists by listing files in it (will error if doesn't exist)
            supabase.storage.from_(bucket_name).list()
        except Exception:
            # Attempt to create bucket
            try:
                supabase.storage.create_bucket(bucket_name, options={"public": True})
            except Exception as bucket_err:
                print(f"[Supabase Storage] Failed to create bucket: {bucket_err}. Using local fallback.")
                raise bucket_err
        
        # Read file binary contents
        file_bytes = file_obj.read()
        file_obj.seek(0) # reset pointer
        
        # Upload
        supabase.storage.from_(bucket_name).upload(
            path=filename,
            file=file_bytes,
            file_options={"content-type": file_obj.content_type}
        )
        
        # Get Public URL
        public_url = supabase.storage.from_(bucket_name).get_public_url(filename)
        print(f"[Supabase Storage] Successfully uploaded to bucket '{bucket_name}': {public_url}")
        return public_url
        
    except Exception as e:
        print(f"[Supabase Storage Error] File upload failed: {e}. Falling back to local upload.")
        # Local upload fallback
        upload_dir = Config.UPLOAD_FOLDER
        if not os.path.exists(upload_dir):
            os.makedirs(upload_dir, exist_ok=True)
            
        file_path = os.path.join(upload_dir, filename)
        file_obj.save(file_path)
        
        # Return web-accessible path
        return f"/static/uploads/{filename}"
