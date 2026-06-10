import sqlite3
import json
from app.database.db_setup import create_connection

def save_upload(filename, file_type):
    """Upload details database lo save chestundi"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO uploads (filename, file_type) VALUES (?, ?)",
        (filename, file_type)
    )
    conn.commit()
    upload_id = cursor.lastrowid
    conn.close()
    return upload_id

def save_ats_score(upload_id, score, breakdown):
    """ATS score database lo save chestundi"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO ats_scores (upload_id, score, breakdown) VALUES (?, ?, ?)",
        (upload_id, score, json.dumps(breakdown))
    )
    conn.commit()
    conn.close()

def save_analysis_report(upload_id, report_type, content):
    """Analysis report database lo save chestundi"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO analysis_reports (upload_id, report_type, content) VALUES (?, ?, ?)",
        (upload_id, report_type, content)
    )
    conn.commit()
    conn.close()

def get_all_uploads():
    """Anni uploads history fetch chestundi"""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM uploads ORDER BY upload_time DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows