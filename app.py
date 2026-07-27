from flask import Flask, send_from_directory
import os

from config import Config
from database import db
from extensions import bcrypt, csrf
from routes.auth import auth
from routes.incidents import incidents


app = Flask(
    __name__,
    static_folder="static"
)

csrf.init_app(app)

app.config["UPLOAD_FOLDER"] = "uploads"

app.config["SESSION_COOKIE_HTTPONLY"] = True

app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

app.config["SESSION_COOKIE_SECURE"] = False

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

app.config.from_object(Config)


@app.route("/uploads/<filename>")
def uploaded_file(filename):

    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename
    )


db.init_app(app)


bcrypt.init_app(app)


app.register_blueprint(auth)


app.register_blueprint(incidents)


from models.models import User, Incident, AuditLog, Recommendation


@app.route("/")
def home():
    return "Welcome to CyberGuard"

@app.after_request
def add_security_headers(response):

    response.headers["X-Content-Type-Options"] = "nosniff"

    response.headers["X-Frame-Options"] = "DENY"

    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self' https://cdn.jsdelivr.net 'unsafe-inline'; "
        "style-src 'self' 'unsafe-inline'; "
    )

    return response

if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)