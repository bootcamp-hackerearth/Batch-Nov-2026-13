
import os
from dotenv import load_dotenv

load_dotenv()


class ConfigurationError(Exception):
    pass



def get_required_env(variable_name):

    value = os.environ.get(variable_name)

    if not value:
        raise ConfigurationError(
            f"Missing required environment variable: {variable_name}"
        )

    return value


class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "dev-secret-key"
    )

    
    API_PREFIX = "/api/v2"



class DevelopmentConfig(Config):

    DEBUG = True



class TestConfig(Config):

    TESTING = True
    DATABASE_URL = "sqlite:///:memory:"



class ProductionConfig(Config):

    DEBUG = False
    DATABASE_URL = get_required_env("DATABASE_URL")
