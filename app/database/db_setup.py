import sqlite3

def create_connection():
    """Database connection create chestundi"""
    conn = sqlite3.connect("resume_analyzer.db")
    return conn

def create_tables():
    """Anni tables create chestundi"""
    conn = create_connection()
    cursor = conn.cursor()
    
    # Uploads table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS uploads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            file_type TEXT
        )
    ''')
    
    # ATS scores table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ats_scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            upload_id INTEGER,
            score INTEGER,
            breakdown TEXT,
            FOREIGN KEY (upload_id) REFERENCES uploads(id)
        )
    ''')
    
    # Analysis reports table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS analysis_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            upload_id INTEGER,
            report_type TEXT,
            content TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (upload_id) REFERENCES uploads(id)
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Tables created successfully!")