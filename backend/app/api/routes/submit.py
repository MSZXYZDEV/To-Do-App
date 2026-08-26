from flask import Blueprint, request
from app.services.task_service import TaskService

submit_bp = Blueprint('submit', __name__)
class Task:
    def __init__(self, nameTask, descriptionTask, statusType, timetoend, priorityType, typeOfTask, createtime, estimate_time, difficulty_user):         
        self.nameTask = nameTask
        self.descriptionTask = descriptionTask
        self.statusType = statusType
        self.timetoend = timetoend
        self.priorityType = priorityType
        self.typeOfTask = typeOfTask
        self.createtime = createtime
        self.estimate_time = estimate_time
        self.difficulty_user = difficulty_user

@submit_bp.route('/submit', methods=["POST"])
def add_task_endpoint():
    data = request.get_json()

    task = Task (
        data.get('nameTask'),
        data.get('descriptionTask'),
        data.get('statusType'),
        data.get('datetime'),
        data.get('priorityType'),
        data.get('typeOfTask'),
        data.get('createtime'),
        data.get('estimate_time'),
        data.get('difficulty_user'),
    )

    result = TaskService.add_task(task)
    return result, 201

