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
            "descriptionTask": row[1],
            "nameTask": row[2],
            "status": row[3],
            "timetoend": row[4],
            "priorityType": row[5],
            "typeOfTask": row[6],
        })
    conn.close()
        
    return jsonify({
        "status": "ok",
        "tasks": tasks
    })