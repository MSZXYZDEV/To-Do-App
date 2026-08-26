import pandas as pd
from app.database import db
from flask import jsonify, Blueprint
# from sklearn.linear_model import LinearRegression

#soon

def changeTypeToNumber():
    type_Categories = {
        "typetheory",
        "typepractice",  
        "typeproblemsolving",  
        "typereading", 
        "typeproject", 
    }

    conn = db.connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT tasks.id, tasks.typeOfTask, tasks.estimate_time, tasks.difficulty_user, COALESCE(SUM(work_sessions.duration), 0) AS total_duration 
        FROM tasks 
        LEFT JOIN work_sessions ON work_sessions.task_id = tasks.id
        GROUP BY
        tasks.id,
        tasks.typeOfTask,
        tasks.estimate_time,
        tasks.difficulty_user;
    """,)

    typeTasks = cursor.fetchall()

    result = [
        [str(e[1]).strip().lower(), e[2], e[3], e[4]]
        for e in typeTasks
    ]
    df = pd.DataFrame(result, columns=["typeOfTask", "estimate_time", "difficulty_user", "total_duration"])
    df["typeOfTask"] = pd.Categorical(
        df["typeOfTask"],
        categories=type_Categories
    )
    df_encoded = pd.get_dummies(df, columns=["typeOfTask"], prefix="type", dtype=int)
    print(df_encoded)
    conn.close()

changeTypeToNumber()