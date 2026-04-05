from flask import Flask, Blueprint, request, jsonify
import json
from json.decoder import JSONDecodeError
import uuid
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
saveFile = os.path.join(BASE_DIR, 'save.json')

submit_bp = Blueprint('submit', __name__)
@submit_bp.route('/submit', methods=["POST"])

def submit():
    from ...utils.sorting import selection_sort

    data = request.get_json()
    name = data.get("name")
    datet = data.get("datetime")
    uid = uuid.uuid4()
    priorityType = data.get("priorityType")
    specialGroup = data.get('specialGroup')
    datatosave = {
          "task": name,
          "timetoend": datet, 
          "uid": str(uid),
          "priorityType": priorityType,
          "specialGroup": specialGroup,
    }
    if name == '':
        res = jsonify({
            "status": "error",
            "uid": '{uid}',
            "message": 'Nie wprowadzono żadnych danych'
        })
    else: 
        if datet == '':
            res = jsonify({
                "status": "ok",
                "uid": str(uid),
                "message": f'{name}, wykonać do: nieokreślony'
            })
            with open(saveFile, 'r', encoding='utf-8') as r:
                try:
                    readData = json.load(r)
                except JSONDecodeError: 
                    readData = []
                with open(saveFile, 'w', encoding='utf-8') as f:
                    newData = readData + [datatosave]
                    json.dump(newData, f, ensure_ascii=False, indent=4)     
        else:
            res = jsonify({
                "status": "ok",
                "uid": str(uid),
                "message": f"{specialGroup} - {name}, priorytet: {priorityType}, należy wykonać do: {datet} "
            })
            with open(saveFile, 'r', encoding='utf-8') as r:
                try:
                    readData = json.load(r)
                except JSONDecodeError: 
                    readData = []
                with open(saveFile, 'w', encoding='utf-8') as f:
                    newData = readData + [datatosave]
                    selection_sort(newData)
                    json.dump(newData, f, ensure_ascii=False, indent=4)   
                print('nowe zadanie w save.json: ', newData)     
    return res
    
#trzeba zrobić uid zeby był generowany przez backend i zeby nadawalo w backendzie a pozniej nadawalo na froncie
# sprawdzić czy zostały wprowadzony tylko backspace i ewentualne wyswietlenie nowego komunikatu