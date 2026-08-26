from flask import Blueprint, jsonify
from app.database import db


getTask_bp = Blueprint('get', __name__)
@getTask_bp.route('/task/<int:id>', methods=['GET'])

def getTaskById(id):
    
    conn = db.connect()
    cursor = conn.cursor()
    
    cursor.execute("select * FROM tasks WHERE id = ?", (id,))
    rows = cursor.fetchall()

    tasks = []
    for row in rows: 
        print(row[6])
        tasks.append({
            "id": row[0],
            "descriptionTask": row[1],
            "nameTask": row[2],
            "status": row[3],
            "timetoend": row[4],
            "priorityType": row[5],
            "typeOfTask": row[6],
            "createtime": row[7],
        })
    conn.close()
    return jsonify({"status": "ok", "tasks": tasks})
