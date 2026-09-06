from flask import Flask

from app.api.routes.submit import submit_bp
from app.api.routes.deleteTask import delete_bp
from app.api.routes.loadTask import load_bp
from app.api.routes.getTask import getTask_bp
from app.api.routes.getTasksDone import getTaskDone_bp
from app.api.routes.sessionTask import startSession_bp
from app.api.routes.sessionTask import stopSession_bp
from app.api.routes.dificulty import setDificulty_bp
from app.api.routes.endtask import endTask_bp 
from app.api.routes.upcomingDeadline import deadline_bp

# from app.api.routes.submit import tasks

from app.database.db import create_table

app = Flask(__name__)

app.register_blueprint(submit_bp, url_prefix="/api")
app.register_blueprint(delete_bp, url_prefix='/api')
app.register_blueprint(load_bp, url_prefix='/api')
app.register_blueprint(getTask_bp, url_prefix='/api')
app.register_blueprint(getTaskDone_bp, url_prefix="/api")
app.register_blueprint(startSession_bp, url_prefix='/api')
app.register_blueprint(stopSession_bp, url_prefix='/api')
app.register_blueprint(setDificulty_bp, url_prefix='/api')
app.register_blueprint(endTask_bp, url_prefix='/api')
app.register_blueprint(deadline_bp, url_prefix='/api')
# app.register_blueprint(tasks, url_prefix='/api')

create_table()

if __name__ == "__main__":
    app.run(debug=True)