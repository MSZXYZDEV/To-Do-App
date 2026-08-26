from flask import jsonify, Blueprint
from app.database import db

setDificulty_bp = Blueprint('setDificulty', __name__)
@setDificulty_bp.route('dashboard', methods=['GET'])
def dashboard():
    conn = db.connect()
    cursor = conn.cursor()

    cursor.execute("""SELECT * FROM tasks""")
    tasks = cursor.fetchall()

    cursor.execute("""SELECT 
    task_id, 
    SUM(duration) as total_duration, 
    SUM(pause_count) as total_pauses,
    COUNT(*) as sessions_count 
    FROM work_sessions 
    WHERE duration IS NOT NULL
    GROUP BY task_id
    """)
    row = cursor.fetchall()
    results = []   
    for i in row:
        for task in tasks:
            nameTask = task[1]
            task_id = i[0]
            total_duration = i[1] or 0
            total_pauses = i[2] or 0
            sessions_count = i[3] or 0
            estimate_time = task[9]
            difficulty_real = (
                (total_duration / 1800) + (total_pauses * 0.5) + (sessions_count * 0.3)
            )
            accuracy = total_duration / estimate_time
            if task[0] == task_id:            
                results.append({
                    "nameTask": nameTask,
                    "task_id": task_id,
                    "total_duration": total_duration,
                    "total_pauses": total_pauses,
                    "session_count": sessions_count,
                    "difficulty_real": difficulty_real,
                    "accuracy": accuracy
                })
    conn.close()
    return jsonify({"success": True, "data": results})