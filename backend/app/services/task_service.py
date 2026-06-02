from app.database import db
from flask import jsonify
class TaskService:
    @staticmethod
    def add_task(task):
        conn = db.connect()
        cursor = conn.cursor()
        

        if task.name == '': 
            print('nie wprowadzono taska')
        else:
            cursor.execute("""
                        INSERT INTO tasks (task, timetoend, priorityType, specialGroup)
                        VALUES (?, ?, ?, ?)
                        """, (task.name, task.timetoend, task.priorityType, task.specialGroup))
        

        
        conn.commit()
        task_id = cursor.lastrowid
        conn.close()
        return jsonify({
            "status": "ok",
            "id": task_id,
            "message": f"{task.name}, {task.priorityType}, {task.specialGroup},{task.timetoend}"
        })