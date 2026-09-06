from app.database import db
from flask import Blueprint, request, jsonify


deadline_bp = Blueprint('deadline', __name__)
@deadline_bp.route('/deadline', methods=['GET']) 

def upcomingTime():

    conn = db.connect()
    cursor = conn.cursor()

    cursor.execute(
        """ SELECT id, nameTask, timetoend FROM tasks WHERE timetoend >= date('now')
        ORDER BY timetoend ASC  
        """)

    data = cursor.fetchall()
    dataTasks = []
    # print(data)
    for i in data:
        dataTasks.append({
            "id": i[0],
            "nameTask": i[1],
            "timetoend": i[2]
        }) 
    
    # cursor.commit()
    return jsonify({"success": True, "dataTasks": dataTasks}), 201
    conn.close()

