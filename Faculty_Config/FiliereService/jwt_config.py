from flask_jwt_extended import JWTManager
from config import Config

def init_jwt(app):
    app.config["JWT_ALGORITHM"] = Config.JWT_ALGORITHM
    app.config["JWT_PUBLIC_KEY"] = Config.JWT_PUBLIC_KEY

    JWTManager(app)
