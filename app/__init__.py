from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate

#define extensions
db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()

app = Flask(__name__)
app.config["SECRET_KEY"] = 'jameskiokosteve'
app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///users.db'
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

#initialize extensions with the app
db.init_app(app)
login_manager.init_app(app)
migrate.init_app(app,db)


@login_manager.user_loader
def load_user(user_id):
    from app.models import Users,Employees
    return Users.query.get(int(user_id))

from app import routes, models


