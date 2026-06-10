from flask import Blueprint, render_template, redirect, url_for,request, flash
from flask_login import login_user, logout_user, login_required
from blueprintapp.app import db, bcrypt
from blueprintapp.miembros.models import Miembro

bp_auth = Blueprint('bp_auth',__name__,template_folder='templates')

@bp_auth.route("/register", methods=['GET','POST'])
def register():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        username = request.form.get('username')
        password = request.form.get('password')


        miembro_existente = Miembro.query.filter_by(username=username).first()

        if miembro_existente:
            flash("El nombre de usuario ya existe, por favor elige otro","danger")
            return redirect(url_for('bp_auth.register'))
        
        #Generamos un hash seguro para guardar la contraseña
        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

        nuevo_miembro = Miembro(
            nombre=nombre,
            email = email,
            username = username,
            password = hashed_password
        )

        db.session.add(nuevo_miembro)
        db.session.commit()

        flash("Usuario registrado exitosamente, por favor inicia sesión.", "success")
        return redirect(url_for("bp_auth.login"))
    
    return render_template("auth/register.html")


@bp_auth.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('password')

        miembro = Miembro.query.filter_by(username=username).first()

        # Comprobar la existencia del usuario y verificar la firma de la contraseña
        if miembro and bcrypt.check_password_hash(miembro.password, password):
            login_user(miembro)
            flash("Inicio de sesión exitoso", "success")
            return redirect(url_for("bp_core.index"))
        
        flash("Usuario o contraseña incorrectos, intentar de nuevo.", "danger")

    return render_template("auth/login.html")

@bp_auth.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada exitosamente.", "success")
    return redirect(url_for("bp_auth.login"))