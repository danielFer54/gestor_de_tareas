import os

#   Clase de configuración principal para la aplicación Flask con parámetros esenciales como la conexión a la base de datos
class Config:
    SQLALCHEMY_DATABASE_URI = "postgresql://usuario:123456@localhost/gestor_tareas"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    SECRET_KEY = os.environ.get("SECRET_KEY", "clave-secreta-desarrollo")
