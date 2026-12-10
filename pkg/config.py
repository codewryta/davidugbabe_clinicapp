class config:
    APP_NAME = "FlaskApp"
    ADMIN_EMAIL = "admin@example.com"


class DevelopmentConfig(config):
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost/clinicapp"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY='yoursecuredsecretkey'