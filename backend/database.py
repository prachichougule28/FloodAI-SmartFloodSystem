import psycopg2
from config import *

def get_connection():

    return psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )

def save_prediction(
    water_level,
    risk_status,
    probability
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO water_readings
        (
            water_level,
            risk_status,
            probability
        )
        VALUES (%s,%s,%s)
        """,
        (
    float(water_level),
    str(risk_status),
    float(probability)
)
    )

    conn.commit()

    cur.close()

    conn.close()

def get_latest_reading():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        SELECT
            water_level,
            risk_status,
            probability,
            created_at
        FROM water_readings
        ORDER BY id DESC
        LIMIT 1
    """)

    data = cur.fetchone()

    cur.close()
    conn.close()

    return data

def get_recent_readings():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        SELECT water_level
        FROM water_readings
        ORDER BY id DESC
        LIMIT 10
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return [row[0] for row in rows]

def get_alert_history():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        SELECT
            risk_status,
            probability,
            created_at
        FROM water_readings
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return rows