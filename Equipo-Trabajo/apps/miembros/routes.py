# Librerias a usar en el modulo
from flask import Blueprint, redirect, render_template, request, url_for

# Referencia a  la base de datos
from apps.app import db

# Modelos(tablas) con los que interactua el modulo
from apps.miembros.models import Miembro

bp_miembro = Blueprint("bp_miembro", __name__, template_folder="templates")


@bp_miembro.route("/")
def index():
    miembros = Miembro.query.all()
    return render_template("miembro/index.html", miembros=miembros)


@bp_miembro.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "GET":
        return render_template("miembro/create.html")
    else:
        nombre = request.form.get("nombre")
        email = request.form.get("email")
        # Crear un objeto miembro
        miembro = Miembro(nombre=nombre, email=email)
        # Insertar en la base de datos a traves del ORM
        db.session.add(miembro)
        db.session.commit()
        # Redireccion al listado de miembros
        return redirect(url_for("bp_miembro.index"))


@bp_miembro.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    miembro = Miembro.query.get_or_404(id)
    if request.method == "GET":
        return render_template("miembro/edit.html", miembro=miembro)
    else:
        miembro.nombre = request.form.get("nombre")
        miembro.email = request.form.get("email")
        db.session.commit()
        return redirect(url_for("bp_miembro.index"))


@bp_miembro.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    miembro = Miembro.query.get_or_404(id)
    db.session.delete(miembro)
    db.session.commit()
    return redirect(url_for("bp_miembro.index"))
