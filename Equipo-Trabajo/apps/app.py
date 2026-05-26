from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
migrate = Migrate()


def create_app():
    app = Flask(__name__, template_folder="templates")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///bd_equipo"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate.init_app(app, db)

    # 1. Importacion del blueprint(cada modulo)
    from apps.core.routes import bp_core
    from apps.miembros.routes import bp_miembro
    from apps.tareas.routes import bp_tarea

    # 2. Registrar el blueprint(cada modulo)
    app.register_blueprint(bp_miembro, url_prefix="/miembros")
    app.register_blueprint(bp_tarea, url_prefix="/tareas")
    app.register_blueprint(bp_core, url_prefix="/")

    return app
