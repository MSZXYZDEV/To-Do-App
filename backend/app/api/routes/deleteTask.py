from flask import Flask, Blueprint, request, jsonify
import json
from json.decoder import JSONDecodeError
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
saveFile = os.path.join(BASE_DIR, 'save.json')

delete_bp = Blueprint('delete', __name__)
@delete_bp.route('/delete/<uid>', methods=['DELETE'])

def delete(uid):
    try:
        with open(saveFile, 'r', encoding='utf-8') as r:
            dataload = json.load(r)
    except (FileNotFoundError, json.JSONDecodeError):
        dataload = []

    print('Obecne zadanie:', dataload)
    new_data = [task for task in dataload if task['uid'] != uid]

    if len(new_data) == len(dataload):
        return jsonify({
            "status": "error", 
            "message": "Task nie znaleziony"
            }), 404

    with open(saveFile, 'w', encoding='utf-8') as w:
        json.dump(new_data, w, ensure_ascii=False, indent=4)
    return jsonify({
        "status": "ok", 
        "uid": uid
        }), 200