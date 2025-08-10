
from flask_sqlalchemy import SQLAlchemy
# Inicializa la extensión SQLAlchemy (se asociará a la app en app.py)
db = SQLAlchemy()

#  Modelo que representa una tarea en el gestor de tareas.
class Tarea(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    descripcion = db.Column(db.Text, nullable=False)
    completada = db.Column(db.Boolean, default=False)


