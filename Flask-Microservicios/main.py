from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///peliculas.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Pelicula(db.Model):
    __tablename__ = "peliculas"
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(67), nullable=False)
    genero = db.Column(db.String(44), nullable=False)
    calificacion = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "genero": self.genero,
            "calificacion": self.calificacion,
        }


# Inicio de la aplicacion pantalla principal
@app.route("/")
def main():
    return jsonify({"message": "Bienvenido al sistema de Biblioteca"})


# Listar todas las Peliculas
@app.route("/peliculas", methods=["GET"])
def list_pelis():
    peliculas = Pelicula.query.all()
    return jsonify([pelicula.to_dict() for pelicula in peliculas])


# Filtrar por id pelicula
@app.route("/peliculas/<int:id>", methods=["GET"])
def get_peli(id):
    pelicula = Pelicula.query.get(id)
    if pelicula:
        return jsonify(pelicula.to_dict())
    else:
        return jsonify({"error": "Pelicula no encontrada"})


@app.route("/peliculas", methods=["POST"])
def add_peli():
    data = request.get_json()
    if data:
        titulo = data["titulo"]
        genero = data["genero"]
        calificacion = data["calificacion"]
        obj_pelicula = Pelicula(titulo=titulo, genero=genero, calificacion=calificacion)
        db.session.add(obj_pelicula)
        db.session.commit()

        return jsonify(obj_pelicula.to_dict())
    else:
        return jsonify({"error": "Datos Innesarios o algo salio mal"})


@app.route("/peliculas/<int:id>", methods=["PUT"])
def update_peli(id):
    peli = Pelicula.query.filter_by(id=id).first()
    if peli:
        json_peli = request.get_json()
        peli.titulo = json_peli.get("titulo")
        peli.genero = json_peli.get("genero")
        peli.calificacion = json_peli.get("calificacion")

        db.session.commit()
        return jsonify(peli.to_dict())
    else:
        return jsonify({"error": "Pelicula no encontrada para modificar"})


@app.route("/peliculas/<int:id>", methods=["DELETE"])
def del_peli(id):
    peli = Pelicula.query.filter_by(id=id).first()
    if peli:
        db.session.delete(peli)
        db.session.commit()

        return jsonify({"Correcto": "Pelicula eliminada exitosamente"})
    else:
        return jsonify({"error": "Pelicula no encontrada"})


# Inicio app
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
