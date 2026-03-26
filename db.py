from datetime import datetime
import os
import sqlite3
import constants as C

def get_connection():
    new_db = not os.path.exists(C.DB_FILE)
    conn = sqlite3.connect(C.DB_FILE)
    conn.row_factory = sqlite3.Row
    if new_db:
        init_db()
    return conn

def init_db():
    conn = sqlite3.connect(C.DB_FILE)
    c = conn.cursor()
    with open(C.DB_SCHEMA_FILE, "r") as f:
        c.executescript(f.read())
    with open(C.DB_SEED_FILE, "r") as f:
        c.executescript(f.read())
    conn.commit()
    conn.close()

def get_plant_details():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM plants")
    plants = c.fetchall()
    conn.close()
    total = len(plants)
    return total, plants

def water_plants(ids):
    conn = get_connection()
    c = conn.cursor()
    now = datetime.now().isoformat()

    valid_ids = []
    for plant_id in ids:
        c.execute("SELECT id FROM plants WHERE id = ?", (plant_id,))
        if c.fetchone():
            c.execute(
                "UPDATE plants SET last_watered = ? WHERE id = ?",
                (now, plant_id)
            )
            c.execute(
                "INSERT INTO events (plant_id, type, timestamp) VALUES (?, 'watering', ?)",
                (plant_id, now)
            )
            valid_ids.append(plant_id)
        else:
            print(f"Plant ID: '{plant_id}' does not exist, skipping.")

    conn.commit()
    conn.close()
    if valid_ids:
        print(f"Watered plants: {valid_ids}")