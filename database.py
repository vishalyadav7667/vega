import sqlite3
from datetime import datetime

DB_NAME = 'traffic_log.db'

def init_db():
    """Create database and table if they don't exist"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS signal_log (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp   TEXT NOT NULL,
            green_lane  TEXT NOT NULL,
            lane_a_count INTEGER,
            lane_b_count INTEGER,
            reason      TEXT,
            emergency   INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()
    print("✅ Database ready: traffic_log.db")

def log_decision(green_lane, a_count, b_count, reason, emergency=False):
    """Save one signal decision to the database"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO signal_log
        (timestamp, green_lane, lane_a_count, lane_b_count, reason, emergency)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        green_lane,
        a_count,
        b_count,
        reason,
        int(emergency)
    ))
    conn.commit()
    conn.close()

def get_stats():
    """Fetch last 20 logged decisions"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM signal_log ORDER BY id DESC LIMIT 20')
    rows = cursor.fetchall()
    conn.close()
    return rows

def print_stats():
    """Print stats in terminal - useful for testing"""
    rows = get_stats()
    print("\n📊 Last 20 Signal Decisions:")
    print(f"{'ID':<5} {'Time':<22} {'Green':<8} {'A Cars':<8} {'B Cars':<8} {'Emergency':<10} {'Reason'}")
    print("-" * 90)
    for row in rows:
        print(f"{row[0]:<5} {row[1]:<22} {row[2]:<8} {row[3]:<8} {row[4]:<8} {str(bool(row[6])):<10} {row[5]}")