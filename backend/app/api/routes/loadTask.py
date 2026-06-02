from flask import Blueprint, jsonify
from app.database import db

load_bp = Blueprint('tasks', __name__)
@load_bp.route('/tasks', methods=['GET'])
def get_tasks():
    conn = db.connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
        
    tasks = []
    for row in rows:
        tasks.append({
            "id": row[0],
            "task": row[1],
            "timetoend": row[2],
            "priorityType": row[3],
            "specialGroup": row[4],
        })
    conn.close()
        
    return jsonify({
        "status": "ok",
        "tasks": tasks
    })