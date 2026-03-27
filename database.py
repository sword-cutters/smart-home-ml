import sqlite3


# -------------------------
# CREATE DATABASE + TABLE
# -------------------------

def init_db():

    conn = sqlite3.connect("smart_home.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS records (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            temperature REAL,
            humidity REAL,
            motion INTEGER,
            hour INTEGER,

            energy REAL,
            anomaly TEXT,
            behavior INTEGER,

            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


# -------------------------
# INSERT RECORD
# -------------------------

def insert_record(temp, humidity, motion, hour, energy, anomaly, behavior):

    conn = sqlite3.connect("smart_home.db")

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO records
        (temperature, humidity, motion, hour, energy, anomaly, behavior)

        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (temp, humidity, motion, hour, energy, anomaly, behavior))

    conn.commit()
    conn.close()


# -------------------------
# GET ALL RECORDS
# -------------------------

def get_all_records():

    conn = sqlite3.connect("smart_home.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM records")

    rows = cursor.fetchall()

    conn.close()

    return rows
