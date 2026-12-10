from flask import Flask
from flask_migrate import Migrate
from pkg.config import DevelopmentConfig
from pkg.models import db, Doctor

app = Flask(__name__)

app.config.from_object(DevelopmentConfig)

db.init_app(app)

migrate = Migrate(app, db)

from pkg import page_routes