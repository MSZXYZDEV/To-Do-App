from flask import Blueprint, request, jsonify
from app.services.endTask_service import end_task

endTask_bp = Blueprint('endTask', __name__)
@endTask_bp.route('endTask/<int:id>', methods=['POST'])

def endTask(id):
    data = request.get_json()
    newStatus = data.get('statusType')

    result = end_task(id, newStatus)
    return jsonify(result), 201