import os
from flask import Flask
from dotenv import load_dotenv
from models import db
from routes import api_bp
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager

load_dotenv()

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URI")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")

db.init_app(app)

migrate = Migrate(app, db)

jwt = JWTManager(app)

app.register_blueprint(api_bp, url_prefix="/api")


if __name__ == "__main__":

    puerto = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG") == "True"

    app.run(port=puerto, debug=debug)
    