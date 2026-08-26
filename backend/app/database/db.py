import sqlite3

DB_NAME = 'todo.db'

def connect():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = connect()
    cursor = conn.cursor()

    #Table for tasks 
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nameTask TEXT NOT NULL,
        descriptionTask TEXT,
        statusType TEXT CHECK(statusType IN ('todo', 'doing', 'done')) NOT NULL,
        timetoend TEXT,
        priorityType TEXT CHECK(priorityType IN ('hard', 'medium', 'small')) NOT NULL,
        typeOfTask TEXT,
        createtime TEXT,
        estimate_time INTEGER NOT NULL,
        difficulty_user INTEGER CHECK(difficulty_user BETWEEN 1 AND 6) NOT NULL,
        difficulty_real INTEGER,
        type TEXT
    )
    """)

    #table work session task
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS work_sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_id INTEGER,
        start_time DATETIME,
        end_time DATETIME,
        duration INTEGER,
        pause_count INTEGER,
        statusType TEXT,
        dayofweek TEXT,
        timeofday INTEGER,

        fOREIGN KEY(task_id) REFERENCES tasks(id)
    )   
    """)
    # try: 
    #     cursor.execute("ALTER TABLE work_session ADD COLUMN dayofweek TEXT;")
    #     print('Dodano kolumne dayofweek do tabeli work_session')
    # except Exception as day:
    #     pass
    #table where tasks change to archive
    # cursor.execute(""" 
    # CREATE TABLE IF NOT EXISTS tasksArchive ( 
    #                id INTEGER PRIMARY KEY AUTOINCREMENT,
    #                task TEXT NOT NULL,
    #                timetoend TEXT,
    #                priorityType TEXT CHECK(priorityType IN ('HARD', 'MEDIUM', 'SMALL')) NOT NULL,
    #                specialGroup TEXT,
    #                createtime TEXT,
    #                endtime TEXT
    #                )
    #                """)
    
    conn.commit()
    conn.close()

