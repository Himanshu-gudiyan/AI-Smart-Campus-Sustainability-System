import sqlite3
import pandas as pd

DB_PATH = "database/campussense.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def get_all_predictions():

    conn = get_connection()

    df = pd.read_sql(
        "SELECT * FROM waste_predictions ORDER BY id DESC",
        conn
    )

    conn.close()

    return df


def delete_all_predictions():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM waste_predictions"
    )

    conn.commit()

    conn.close()


def total_predictions():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM waste_predictions"
    )

    total = cursor.fetchone()[0]

    conn.close()

    return total