from flask import Flask, render_template, jsonify

from app.weather import obtener_clima


def create_app():
    """
    Crea y configura la aplicación Flask.
    """

    app = Flask(__name__)

    @app.route("/")
    def inicio():
        clima = obtener_clima()

        return render_template(
            "index.html",
            clima=clima
        )

    @app.route("/api/clima")
    def api_clima():
        """
        Devuelve los datos meteorológicos en formato JSON.
        """

        clima = obtener_clima()

        return jsonify(clima)

    return app
