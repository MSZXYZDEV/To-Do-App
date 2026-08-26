from flask import Blueprint, jsonify
from app.database import db


getTaskDone_bp = Blueprint('getTaskDone', __name__)
@getTaskDone_bp.route('/taskDone', methods=['GET'])

def getTaskDoneByStatusType():
    conn = db.connect()
    cursor = conn.cursor()

    cursor.execute("select * FROM tasks WHERE statusType = ?", ("done",))
    rows = cursor.fetchall()

    tasksDone = []
    for row in rows: 
        tasksDone.append({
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

    return jsonify({"status": "ok", "tasksDone": tasksDone})