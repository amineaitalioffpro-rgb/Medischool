from flask import Flask, render_template
from config import SECRET_KEY

# Import des routes (Blueprints)
from routes.eleves_routes import eleves_bp
from routes.personnel_routes import personnel_bp
from routes.dossiers_routes import dossiers_bp
from routes.consultations_routes import consultations_bp
from routes.vaccinations_routes import vaccinations_bp
from routes.prescriptions_routes import prescriptions_bp   

def create_app():
    app = Flask(__name__)
    app.secret_key = SECRET_KEY

    # ===== Enregistrement des Blueprints =====
    app.register_blueprint(eleves_bp, url_prefix="/eleves")
    app.register_blueprint(personnel_bp, url_prefix="/personnel")
    app.register_blueprint(dossiers_bp, url_prefix="/dossiers")
    app.register_blueprint(consultations_bp, url_prefix="/consultations")
    app.register_blueprint(vaccinations_bp, url_prefix="/vaccinations")
    app.register_blueprint(prescriptions_bp, url_prefix="/prescriptions")  # <-- ACTIVÉ

    # ===== Route principale =====
    @app.route("/")
    def dashboard():
        return render_template("dashboard.html")

    return app


# ===== Démarrage du serveur =====
if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
