from flask import Flask, jsonify


def create_app():

    app = Flask(__name__)

    @app.route("/")
    def home():
        return jsonify({
            "application": "Advanced DevSecOps Pipeline",
            "message": "Application running successfully",
            "version": "1.0.0"
        })

    @app.route("/health")
    def health():
        return jsonify({
            "status": "healthy"
        }), 200

    @app.route("/api/info")
    def info():
        return jsonify({
            "application": "DevSecOps Flask Application",
            "version": "1.0.0",
            "environment": "development"
        })

    return app