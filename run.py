from blueprintapp.app import create_app

flask_app = create_app()

if __name__ == "__main__":
    flask_app.run(debug=True)

    #PARA ESPECIFICAR LA VARIABLE DE ENTORNO:  $env:FLASK_APP="run:flask_app"  --> en consola