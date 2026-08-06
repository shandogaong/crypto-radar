import sqlite3
from datetime import datetime

DB="data/crypto_radar.db"

def initialize():
    conn=sqlite3.connect(DB)
    cur=conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS tokens(
        address TEXT PRIMARY KEY,
        name TEXT,
        first_seen TEXT,
        last_seen TEXT,
        status TEXT,
        latest_fdv REAL,
        latest_reserve REAL,
        latest_volume REAL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS snapshots(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        time TEXT,
        address TEXT,
        name TEXT,
        reserve REAL,
        fdv REAL,
        volume24h REAL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS signals(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        time TEXT,
        address TEXT,
        signal TEXT,
        score REAL
    )
    """)

    conn.commit()
    conn.close()

def save_pools(pools):
    conn=sqlite3.connect(DB)
    cur=conn.cursor()
    now=datetime.now().isoformat()

    for pool in pools:
        a=pool.get("attributes",{})
        address=a.get("base_token_address") or a.get("address") or a.get("name")
        name=a.get("name")

        reserve=float(a.get("reserve_in_usd") or 0)
        fdv=float(a.get("fdv_usd") or 0)
        vol=float(a.get("volume_usd",{}).get("h24") or 0)

        cur.execute("""
        INSERT OR IGNORE INTO tokens
        (address,name,first_seen,last_seen,status,latest_fdv,latest_reserve,latest_volume)
        VALUES(?,?,?,?,?,?,?,?)
        """,(address,name,now,now,"DISCOVERED",fdv,reserve,vol))

        cur.execute("""
        UPDATE tokens
        SET last_seen=?,latest_fdv=?,latest_reserve=?,latest_volume=?
        WHERE address=?
        """,(now,fdv,reserve,vol,address))

        cur.execute("""
        INSERT INTO snapshots(time,address,name,reserve,fdv,volume24h)
        VALUES(?,?,?,?,?,?)
        """,(now,address,name,reserve,fdv,vol))

    conn.commit()
    conn.close()

def show_summary():
    conn=sqlite3.connect(DB)
    cur=conn.cursor()

    cur.execute("SELECT COUNT(*) FROM tokens")
    tokens=cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM snapshots")
    snaps=cur.fetchone()[0]

    print("="*55)
    print("CRYPTO RADAR v0.3")
    print("="*55)
    print(f"Unique Tokens : {tokens}")
    print(f"Snapshots     : {snaps}")
    print("="*55)
    conn.close()
