import os
class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "mysql+pymysql://root:YOUR_MYSQL_PASSWORD@localhost/trainee_api")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    TESTING = False
    PROPAGATE_EXCEPTIONS = False
class TestConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.getenv("TEST_DATABASE_URL", "mysql+pymysql://root:YOUR_MYSQL_PASSWORD@localhost/trainee_api_test")
    TESTING = True
    PROPAGATE_EXCEPTIONS = False
