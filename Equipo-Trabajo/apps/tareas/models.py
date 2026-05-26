from apps.app import db


class Tarea(db.Model):
    __tablename__ = "tareas"
    id = db.Column(db.Integer, primary_key=True)
    descripcion = db.Column(db.String, nullable=False)
    completada = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f"<Tarea: {self.descripcion}> - Completada: {self.completada}"
