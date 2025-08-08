from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from controllers.car_growth_controller import car_growth_bp

def create_app() -> Flask:
    load_dotenv()  # loads .env
    app = Flask(__name__)
    CORS(app)
    app.config["JSON_SORT_KEYS"] = False

    # Routes / Blueprints
    app.register_blueprint(car_growth_bp, url_prefix="/api")

    @app.get("/")
    def root():
        return jsonify({
            "name": "Car Growth API",
            "try": "/api/car_growth?from=2018-01-01&to=2021-12-31&state=VIC"
        })

    @app.get("/api/health")
    def health():
        return {"status": "ok"}

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
