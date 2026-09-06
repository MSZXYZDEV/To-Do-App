from flask import Blueprint, jsonify
from app.database import db

delete_bp = Blueprint('delete', __name__)
@delete_bp.route('/delete/<int:id>', methods=['DELETE'])

def delete(id):
    conn = db.connect()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM tasks WHERE id = ?", (id,))

    conn.commit()
    conn.close()

    return jsonify({"status": "ok",
                    "message": "Zadanie zostało usunięte", 
                    "id": id
                    }), 200

