from flask import Flask
from flask_migrate import Migrate
from pkg.config import DevelopmentConfig
from flask_wtf.csrf import CSRFProtect

#application factory function
def create_app():
    from pkg.models import db
    from pkg.page import page_bp

    app = Flask(__name__)

    app.config.from_object(DevelopmentConfig)

    db.init_app(app)
    migrate = Migrate(app, db)
    csrf = CSRFProtect(app) #This ensures that the app is now more secure than before(Checks if we have the csrf token)

    app.register_blueprint(page_bp, url_prefix='/pages')


    return app

app = create_app()


