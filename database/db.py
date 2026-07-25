import sqlite3
import pandas as pd

DATABASE = "database/campussense.db"


def get_connection():
    return sqlite3.connect(DATABASE)


def create_tables():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS waste_predictions(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        fill_level INTEGER,

        footfall INTEGER,

        weather TEXT,

        weekend TEXT,

        prediction TEXT,

        confidence REAL,

        ai_report TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


def save_prediction(
    fill_level,
    footfall,
    weather,
    weekend,
    prediction,
    confidence,
    ai_report
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO waste_predictions(

        fill_level,
        footfall,
        weather,
        weekend,
        prediction,
        confidence,
        ai_report

    )

    VALUES(?,?,?,?,?,?,?)

    """,(

        fill_level,
        footfall,
        weather,
        weekend,
        prediction,
        confidence,
        ai_report

    ))

    conn.commit()
    conn.close()


def get_prediction_history():

    conn = get_connection()

    df = pd.read_sql(

        """
        SELECT *

        FROM waste_predictions

        ORDER BY id DESC

        """,

        conn

    )

    conn.close()

    return df

def dashboard_stats():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM waste_predictions")
    total_predictions = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM waste_predictions
        WHERE prediction='Overflow Expected'
    """)
    overflow = cursor.fetchone()[0]

    cursor.execute("""
        SELECT AVG(confidence)
        FROM waste_predictions
    """)

    avg_confidence = cursor.fetchone()[0]

    if avg_confidence is None:
        avg_confidence = 0

    conn.close()

    return {

        "total_predictions": total_predictions,

        "overflow": overflow,

        "avg_confidence": round(avg_confidence,2)

    }

# =====================================================
# USER AUTHENTICATION DATABASE
# =====================================================

import sqlite3


def create_users_table():

    conn = sqlite3.connect("database/campussense.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            full_name TEXT NOT NULL,

            email TEXT UNIQUE NOT NULL,

            password TEXT NOT NULL,

            college TEXT,

            role TEXT DEFAULT 'Student',

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    conn.commit()

    conn.close()

def register_user(
    full_name,
    email,
    password,
    college,
    role="Student"
):

    conn = sqlite3.connect("database/campussense.db")

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO users
            (
                full_name,
                email,
                password,
                college,
                role
            )

            VALUES
            (
                ?,
                ?,
                ?,
                ?,
                ?
            )
            """,
            (
                full_name,
                email,
                password,
                college,
                role
            )
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        conn.close()

def get_user(email):

    conn = sqlite3.connect("database/campussense.db")

    cursor = conn.cursor()

    cursor.execute(

        """
        SELECT *
        FROM users
        WHERE email=?
        """,

        (email,)

    )

    user = cursor.fetchone()

    conn.close()

    return user

def get_all_users():

    conn = sqlite3.connect("database/campussense.db")

    cursor = conn.cursor()

    cursor.execute(

        """
        SELECT
        id,
        full_name,
        email,
        college,
        role,
        created_at

        FROM users
        ORDER BY id DESC
        """
    )

    data = cursor.fetchall()

    conn.close()

    return data

# =====================================================
# ELECTRICITY AI DATABASE
# =====================================================

def create_electricity_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS electricity_history(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        daily_units REAL,

        monthly_units REAL,

        monthly_bill REAL,

        carbon REAL,

        score REAL,

        ai_report TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


def save_electricity_history(report, ai_report):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO electricity_history(

        daily_units,
        monthly_units,
        monthly_bill,
        carbon,
        score,
        ai_report

    )

    VALUES(?,?,?,?,?,?)

    """,(

        report["daily_units"],
        report["monthly_units"],
        report["monthly_bill"],
        report["carbon"],
        report["score"],
        ai_report

    ))

    conn.commit()
    conn.close()


def get_electricity_history():

    conn = get_connection()

    df = pd.read_sql("""

    SELECT *

    FROM electricity_history

    ORDER BY id DESC

    """, conn)

    conn.close()

    return df

# =====================================================
# WATER AI DATABASE
# =====================================================

def create_water_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS water_history(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        water_quality TEXT,

        safety_status TEXT,

        ai_report TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


def save_water_history(

    water_quality,
    safety_status,
    ai_report

):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO water_history(

        water_quality,

        safety_status,

        ai_report

    )

    VALUES(?,?,?)

    """,(

        water_quality,

        safety_status,

        ai_report

    ))

    conn.commit()
    conn.close()


def get_water_history():

    conn = get_connection()

    df = pd.read_sql("""

    SELECT *

    FROM water_history

    ORDER BY id DESC

    """, conn)

    conn.close()

    return df
# =====================================================
# AI USAGE TRACKING
# =====================================================

def create_ai_usage_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ai_usage(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        module_name TEXT,

        user_name TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


def save_ai_usage(module_name, user_name="Anonymous"):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO ai_usage(
        module_name,
        user_name
    )
    VALUES(?,?)
    """, (
        module_name,
        user_name
    ))

    conn.commit()
    conn.close()


def get_ai_usage_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM ai_usage")

    count = cursor.fetchone()[0]

    conn.close()

    return count


# =====================================================
# DASHBOARD OVERVIEW (MAIN DASHBOARD BRAIN)
# =====================================================

def dashboard_overview():

    conn = get_connection()
    cursor = conn.cursor()

    # -----------------------------------------
    # Waste Predictions
    # -----------------------------------------

    cursor.execute("SELECT COUNT(*) FROM waste_predictions")
    waste_count = cursor.fetchone()[0]

    # -----------------------------------------
    # Electricity Reports
    # -----------------------------------------

    cursor.execute("SELECT COUNT(*) FROM electricity_history")
    electricity_count = cursor.fetchone()[0]

    # -----------------------------------------
    # Water Reports
    # -----------------------------------------

    cursor.execute("SELECT COUNT(*) FROM water_history")
    water_count = cursor.fetchone()[0]

    # -----------------------------------------
    # AI Usage
    # -----------------------------------------

    cursor.execute("SELECT COUNT(*) FROM ai_usage")
    ai_usage = cursor.fetchone()[0]

    # -----------------------------------------
    # Users
    # -----------------------------------------

    cursor.execute("SELECT COUNT(*) FROM users")
    users = cursor.fetchone()[0]

    # -----------------------------------------
    # Carbon Emission (Electricity)
    # -----------------------------------------

    cursor.execute("SELECT SUM(carbon) FROM electricity_history")

    carbon = cursor.fetchone()[0]

    if carbon is None:
        carbon = 0

    # -----------------------------------------
    # Sustainability Score
    # -----------------------------------------

    # Waste Score
    waste_score = max(0, 100 - waste_count)

    # Electricity Score
    cursor.execute("SELECT AVG(score) FROM electricity_history")
    elec_score = cursor.fetchone()[0]

    if elec_score is None:
        elec_score = 75

    # Water Score
    cursor.execute(
        "SELECT COUNT(*) FROM water_history WHERE safety_status='Safe'"
    )
    safe_water = cursor.fetchone()[0]

    water_score = min(100, safe_water * 10 + 50)

    overall_score = round(
        (waste_score * 0.4) +
        (elec_score * 0.3) +
        (water_score * 0.3),
        1
    )

    conn.close()

    return {

        "waste_count": waste_count,

        "electricity_count": electricity_count,

        "water_count": water_count,

        "ai_usage": ai_usage,

        "users": users,

        "carbon": round(carbon, 1),

        "overall_score": overall_score

    }