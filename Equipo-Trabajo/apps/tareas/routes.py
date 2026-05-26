# Librerias a usar en el modulo
from flask import Blueprint, redirect, render_template, request, url_for

# Referencia a  la base de datos
from apps.app import db

# Modelos(tablas) con los que interactua el modulo
from apps.tareas.models import Tarea

bp_tarea = Blueprint("bp_tarea", __name__, template_folder="templates")


@bp_tarea.route("/")
def index():
    tareas = Tarea.query.all()
    return render_template("tareas/index.html", tareas=tareas)


@bp_tarea.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "GET":
        return render_template("tareas/create.html")
    else:
        descripcion = request.form.get("descripcion")
        completada = True if "completada" in request.form.keys() else False
        # Crear un objeto tarea
        tarea = Tarea(descripcion=descripcion, completada=completada)
        # Insertar en la base de datos a traves del ORM
        db.session.add(tarea)
        db.session.commit()
        # Redireccion al listado de tareas
        return redirect(url_for("bp_tarea.index"))


@bp_tarea.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    tarea = Tarea.query.get_or_404(id)
    if request.method == "GET":
        return render_template("tareas/edit.html", tarea=tarea)
    else:
        tarea.descripcion = request.form.get("descripcion")
        tarea.completada = True if "completada" in request.form.keys() else False
        db.session.commit()
        return redirect(url_for("bp_tarea.index"))


@bp_tarea.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    tarea = Tarea.query.get_or_404(id)
    db.session.delete(tarea)
    db.session.commit()
    return redirect(url_for("bp_tarea.index"))
