from flask import request, render_template, redirect, url_for, Blueprint
from flask_login import login_required
from blueprintapp.app import db, bcrypt
#Referencia a la base de datos
from blueprintapp.app import db

#Modelo con los que interactua el modulo
from blueprintapp.miembros.models import Miembro


bp_miembro = Blueprint('bp_miembro',__name__,template_folder='templates')

@bp_miembro.route("/")
@login_required
def index():
    miembros = Miembro.query.all()
    return render_template('miembro/index.html',miembros=miembros)

@bp_miembro.route("/create",methods=['GET','POST'])
@login_required
def create():
    if request.method == 'GET':
        return render_template("miembro/create.html")
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        username = request.form.get('username')  
        password = request.form.get('password') 

        # Encriptar la contraseña antes de guardar
        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8") 
        #CREAR UN OBJETO MIEMBRO

        miembro = Miembro(nombre=nombre,email=email, username=username, password=hashed_password)

        #Insertar en la bd a travez del ORM

        db.session.add(miembro)
        db.session.commit()
        #REDIRECCION AL LISTADO DE MIEMBROS
        return redirect(url_for('bp_miembro.index'))   


@bp_miembro.route("/edit/<int:id>", methods=['GET', 'POST'])
@login_required
def edit(id):
    miembro = Miembro.query.get_or_404(id)
    
    if request.method == 'POST':

        miembro.nombre = request.form.get('nombre')
        miembro.email = request.form.get('email')
        miembro.username = request.form.get('username')
        

        db.session.commit()
        return redirect(url_for('bp_miembro.index'))
        

    return render_template("miembro/edit.html", miembro=miembro)

# 2. RUTA DE ELIMINACIÓN NUEVA
@bp_miembro.route("/delete/<int:id>")
@login_required
def delete(id):
    # Buscamos el registro
    miembro = Miembro.query.get_or_404(id)
    
    # Lo eliminamos y confirmamos los cambios
    db.session.delete(miembro)
    db.session.commit()
    
    return redirect(url_for('bp_miembro.index'))

