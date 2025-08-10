#Liberias necesarias
from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Tarea
from config import Config

# Crea una instancia de la aplicación Flask
app = Flask(__name__)
# Carga la configuración desde la clase Config
app.config.from_object(Config)
# Inicializa la extensión SQLAlchemy con la aplicación Flask
db.init_app(app)

# Endpoint para mostrar la página principal con la lista de tareas y aplicar el filtro opcional para mostrar únicamente las tareas completadas.
@app.route("/")
def index():
    filtro = request.args.get('filtro')

    if filtro == 'completadas':
        tareas = Tarea.query.filter_by(completada=True).order_by(Tarea.id.desc()).all()
    else:
        tareas = Tarea.query.order_by(Tarea.id.desc()).all()

    return render_template("index.html", tareas=tareas)

# Endpoint para agregar nuevas tareas
@app.route("/agregar", methods=["POST"])
def agregar():
    titulo = request.form.get("titulo")
    descripcion = request.form.get("descripcion")

    if titulo:
        nueva_tarea = Tarea(titulo=titulo, descripcion=descripcion)
        db.session.add(nueva_tarea)
        db.session.commit()
        flash("Tarea agregada correctamente.", "success")
    else:
        flash("El título no puede estar vacío.", "danger")

    return redirect(url_for("index"))

# Endpoint para editar una tarea existente
@app.route("/editar/<int:tarea_id>", methods=["POST"])
def editar(tarea_id):
    tarea = Tarea.query.get_or_404(tarea_id)
    nuevo_titulo = request.form.get("titulo")
    nueva_descripcion = request.form.get("descripcion")

    if nuevo_titulo:
        tarea.titulo = nuevo_titulo
        tarea.descripcion = nueva_descripcion
        db.session.commit()
        flash("Tarea actualizada.", "success")
    else:
        flash("El título no puede estar vacío.", "danger")
        
    return redirect(url_for("index"))

# Endpoint para alternar el estado de completado de una tarea.
@app.route("/completar/<int:tarea_id>")
def completar(tarea_id):
    tarea = Tarea.query.get_or_404(tarea_id)
    tarea.completada = not tarea.completada
    db.session.commit()
    return redirect(url_for("index"))

# Endpoint para eliminar tareas existentes
@app.route("/eliminar/<int:tarea_id>")
def eliminar(tarea_id):
    tarea = Tarea.query.get_or_404(tarea_id)
    db.session.delete(tarea)
    db.session.commit()
    flash("Tarea eliminada.", "info")
    return redirect(url_for("index"))

if __name__ == "__main__":
    # Crear tablas antes de iniciar el servidor
    with app.app_context():
        db.create_all()
    app.run(debug=True, host="127.0.0.1", port=5000)
