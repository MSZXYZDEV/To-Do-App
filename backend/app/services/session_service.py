from app.database import db

def start_session(id, newStatus, start_time, dayofweek):
    conn = db.connect()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """UPDATE tasks
            SET statusType = ?
            WHERE id = ?
            AND Lower(statusType) IN ('todo', 'done')
            """,(newStatus, id))

        cursor.execute(
            """INSERT INTO work_sessions (
                task_id,
                start_time,
                statusType,
                dayofweek
            )
            VALUES (?, ?, ?, ?)""", (id, start_time, newStatus, dayofweek))

        conn.commit()

        return {
            "success": True,
            "message": "Zmieniono status zadania",
            "statusType": newStatus,
            "id": id,
            "start_time": start_time,
            "dayofweek": dayofweek
        }

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


def stop_session(id, newStatus, end_time):
    conn = db.connect()
    cursor = conn.cursor()

    try:
        cursor.execute("""UPDATE tasks
            SET statusType = ?
            WHERE id = ?
            AND Lower(statusType) IN ('doing', 'done')
            """, (newStatus, id))

        cursor.execute("""SELECT COALESCE(MAX(pause_count), 0)
            FROM work_sessions
            WHERE task_id = ?
            """, (id,))

        result = cursor.fetchone()
        current_pauses = result[0] if result else 0
        new_pause_count = current_pauses + 1

        cursor.execute(
            """
            SELECT id
            FROM work_sessions
            WHERE task_id = ?
            AND end_time IS NULL
            ORDER BY id DESC
            LIMIT 1
            """,(id,))

        session = cursor.fetchone()

        if not session:
            return {
                "success": False,
                "message": "Brak aktywnej sesji"
            }

        session_id = session[0]

        cursor.execute("""UPDATE work_sessions
            SET
                end_time = substr(replace(replace(?, 'T', ' '), 'Z', ''),1,19),
                statusType = ?,
                pause_count = ?,
                duration = (strftime('%s',substr(replace(replace(?, 'T', ' '), 'Z', ''),1,19))- strftime('%s', start_time))
            WHERE id = ?""",(end_time,newStatus,new_pause_count,end_time,session_id))

        cursor.execute("""SELECT duration
            FROM work_sessions
            WHERE task_id = ?
            ORDER BY id DESC
            LIMIT 1
            """,(id,))

        duration_time = cursor.fetchone()
        session_time = duration_time[0] if duration_time else 0

        conn.commit()

        return {
            "success": True,
            "message": "Zmieniono status zadania",
            "statusType": newStatus,
            "id": id,
            "end_time": end_time,
            "pause_count": new_pause_count,
            "duration": session_time
        }

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


def actual_duration_task(id):
    conn = db.connect()
    cursor = conn.cursor()

    try:
        cursor.execute("""SELECT COALESCE(SUM(duration), 0)
            FROM work_sessions
            WHERE task_id = ?
            """,(id,))

        result = cursor.fetchone()
        duration = result[0] if result else 0

        return duration

    finally:
        conn.close()