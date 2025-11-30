from flask import Flask
from models import db
from routes import routes
from config import Config
from jwt_config import init_jwt

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
init_jwt(app)

app.register_blueprint(routes)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(port=8081)
