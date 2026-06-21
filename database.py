
import sqlite3
import uuid

#Database file name သတ်မှတ်
DB_NAME="jobs.db" 

#database ကို ဖွင့်ပေးတဲ့ function" 
def get_connection():
    conn = sqlite3.connect(DB_NAME)
    #db retrieve, to show like this **row["company"] **
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    #open db
    conn= get_connection()
    #cursor ဆိုတာ SQL command execute လုပ်ဖို့ tool 
    cursor = conn.cursor()
    #create table
    #"""...""" ထဲက SQL command ကို run လုပ်တယ်။
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS jobs (
                   id TEXT PRIMARY KEY,
                   company TEXT NOT NULL,
                   role TEXT NOT NULL,
                   status TEXT NOT NULL,
                   applied_date TEXT NOT NULL,
                   notes TEXT
                   )""")
    conn.commit()
    conn.close

def get_all_jobs():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM jobs")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def add_job(company, role, status, applied_date, notes):
    conn = get_connection()
    cursor = conn.cursor()
    job_id = str(uuid.uuid4())
    cursor.execute(
        "INSERT INTO jobs (id, company, role, status, applied_date, notes) VALUES (?, ?, ?, ?, ?, ?)",
        (job_id, company, role, status, applied_date, notes)
    )
    conn.commit()
    conn.close()
    return job_id

def update_job(job_id, company, role, status, applied_date, notes):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE jobs SET company=?, role=?, status=?, applied_date=?, notes=? WHERE id=?",
        (company, role, status, applied_date, notes, job_id)
    )
    conn.commit()
    conn.close()

def delete_job(job_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM jobs WHERE id=?", (job_id,))
    conn.commit()
    conn.close()

