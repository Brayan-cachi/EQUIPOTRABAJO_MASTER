from blueprintapp.app import db, login_manager

from flask_login import UserMixin

class Miembro(db.Model, UserMixin):
    __tablename__ = "miembros"

    id = db.Column(db.Integer,primary_key=True)
    nombre = db.Column(db.String,nullable=False)
    email = db.Column(db.String,nullable=False)

    username = db.Column(db.String(20),unique=True, nullable=False)
    password = db.Column(db.String(250),nullable=False)

    def __repr__(self):
        return f"<MIEMBRO: {self.nombre} - {self.email}>"
    

@login_manager.user_loader
def load_user(miembro_id):
    return Miembro.query.get(int(miembro_id))


    