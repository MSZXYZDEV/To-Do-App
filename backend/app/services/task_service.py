from app.database import db
from flask import jsonify
class TaskService:
    @staticmethod
    def add_task(task):
        conn = db.connect()
        cursor = conn.cursor()
        

        if task.nameTask == '': 
            print('nie wprowadzono taska')
        else:
            cursor.execute("""
                        INSERT INTO tasks (nameTask, descriptionTask, statusType, timetoend, priorityType, typeOfTask, createtime, estimate_time, difficulty_user)
                        VALUES (?, ?, ?, substr(replace(replace(?, 'T', ' '), 'Z', ' '), 1, 19), ?, ?, substr(replace(replace(?, 'T', ' '), 'Z', ' '), 1, 19), ?, ?)
                        """, (task.nameTask, task.descriptionTask, task.statusType, task.timetoend, task.priorityType, task.typeOfTask, task.createtime, task.estimate_time, task.difficulty_user))
        
        conn.commit()
        task_id = cursor.lastrowid
        conn.close()
        return jsonify({
            "status": "ok",
            "id": task_id,
            "message": f"{task.nameTask}, {task.descriptionTask}, {task.statusType}, {task.priorityType}, {task.typeOfTask},{task.timetoend}, {task.createtime}, {task.difficulty_user}"
        }) 