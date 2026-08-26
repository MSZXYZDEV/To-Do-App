from app.database import db

def end_task(id, newStatus):
    conn = db.connect()
    cursor = conn.cursor()

    cursor.execute("UPDATE tasks SET statusType = ? WHERE id = ? AND Lower(statusType) in ('todo', 'doing')", (newStatus, id))


    conn.commit()
    conn.close()
    return ({
        "newStatus": newStatus,
        "id": id,
        "message": "Pomyśle ustawiono status zadania na zakończony.",
        "success": True
    })