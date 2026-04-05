from flask import Flask, Blueprint, request, jsonify
import json
from json.decoder import JSONDecodeError
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
saveFile = os.path.join(BASE_DIR, 'save.json')

load_bp = Blueprint('load', __name__)
@load_bp.route("/loadsave", methods=["GET"])
def loadsave():
        from app.utils.sorting import selection_sort
        try:
            with open(saveFile, 'r', encoding='utf-8') as r: 
                dataload = json.load(r)
        except (JSONDecodeError, FileNotFoundError):
            dataload = []
            with open(saveFile, 'w', encoding='utf-8') as f:
                    selection_sort(dataload)
                    json.dump(dataload, f, ensure_ascii=False, indent=4)
        return jsonify({
            "status": "ok",
            "tasks": dataload
        })