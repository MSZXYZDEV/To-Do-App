import pandas as pd
from app.database import db
from flask import jsonify, Blueprint
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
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
    # print(df_encoded)
    
    X = df_encoded[["estimate_time", "difficulty_user", "type_typepractice", "type_typetheory", "type_typeproject", "type_typereading", "type_typeproblemsolving"]]
    y = df_encoded["total_duration"]

    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    model = Ridge(alpha=1.0)
    model.fit(X_train_scaled, y_train)
    
    y_pred = model.predict(X_test_scaled)
    print(f"Wspolczynnik R2: {r2_score(y_test, y_pred):.2f}")
    print(f'blad mae: {mean_absolute_error(y_test, y_pred):.2f}')
    print(f'blad rmse: {np.sqrt(mean_squared_error(y_test, y_pred)):.2f}')
    
    joblib.dump(model, 'testModelu.pkl')
    model = joblib.load('testModelu.pkl')
    print(model.coef_)
    print(model.intercept_)
    
    conn.close()

changeTypeToNumber()