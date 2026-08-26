from flask import Blueprint, request, jsonify
from app.services.session_service import start_session, stop_session

startSession_bp = Blueprint('startSession', __name__)
@startSession_bp.route('taskStartSession/<int:id>', methods=['POST'])


def startSession(id):
    data = request.get_json()
    
    newStatus = data.get('statusType')
    start_time = data.get('start_time')
    dayofweek = data.get('dayofweek')

    result = start_session(id, newStatus, start_time, dayofweek)

    return jsonify(result), 201

stopSession_bp = Blueprint('stopSession', __name__)
@stopSession_bp.route('taskStopSession/<int:id>', methods=['POST'])
def stopSession(id):
    data = request.get_json()

    newStatus = data.get('statusType')
    end_time = data.get('end_time')
    result = stop_session(id, newStatus, end_time)

    if not result['success']:
        return jsonify(result), 400

    return jsonify(result), 201
