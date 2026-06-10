from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
migrate = Migrate()
bcrypt = Bcrypt()
login_manager = LoginManager()


# Configuración del redireccionamiento para accesos no autorizados
login_manager.login_view = "bp_auth.login"
login_manager.login_message = "Por favor, inicia sesión para acceder a esta página."
login_manager.login_message_category = "danger"

def create_app():
    app=Flask(__name__, template_folder='templates')

    app.config['SECRET_KEY']='clave_secreta_para_sesiones_y'
    app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///bd_equipo.db'
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False

    #Enlazar la aplicacion con todas las extensiones
    db.init_app(app)
    migrate.init_app(app,db)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    #REGISTRO DE BLUEPRINT
    from blueprintapp.miembros.models import Miembro

    #1. Importacion de Blueprint (Para cada modulo)
    from blueprintapp.miembros.routes import bp_miembro
    from blueprintapp.core.routes import bp_core
    from blueprintapp.tareas.routes import bp_tarea
    from blueprintapp.auth.routes import bp_auth

    #2. Registrar el blueprint (para cada modulo)
    app.register_blueprint(bp_core,url_prefix="/")
    app.register_blueprint(bp_miembro,url_prefix='/miembros')
    app.register_blueprint(bp_tarea,url_prefix="/tareas")
    app.register_blueprint(bp_auth,url_prefix="/auth")

    return app
