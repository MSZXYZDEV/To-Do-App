from flask import Blueprint, request
# from app.database import db
from app.services.task_service import TaskService

submit_bp = Blueprint('submit', __name__)
class Task:
    def __init__(self, name, timetoend, priorityType, specialGroup):         
        self.name = name
        self.timetoend = timetoend
        self.priorityType = priorityType
        self.specialGroup = specialGroup

@submit_bp.route('/submit', methods=["POST"])
def add_task_endpoint():
    data = request.get_json()

    task = Task (
        data.get('name'),
        data.get('datetime'),
        data.get('priorityType').upper(),
        data.get('specialGroup'),
    )

    result = TaskService.add_task(task)
    return result

