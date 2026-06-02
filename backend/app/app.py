from flask import Flask

from app.api.routes.submit import submit_bp
from app.api.routes.deleteTask import delete_bp
from app.api.routes.loadTask import load_bp
# from app.api.routes.submit import tasks

from app.database.db import create_table

app = Flask(__name__)

app.register_blueprint(submit_bp, url_prefix="/api")
app.register_blueprint(delete_bp, url_prefix='/api')
app.register_blueprint(load_bp, url_prefix='/api')
# app.register_blueprint(tasks, url_prefix='/api')

create_table()

if __name__ == "__main__":
    app.run(debug=True)