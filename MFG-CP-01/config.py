
import os

from dotenv import load_dotenv
from sqlalchemy import URL


# Loading environment variables from .env

load_dotenv()


class Config:

    SECRET_KEY = os.environ.get("SECRET_KEY")

    SQLALCHEMY_DATABASE_URI = URL.create(
        drivername="mysql+pymysql",
        username="root",
        password=os.environ.get("DB_PASSWORD"),
        host="localhost",
        port=3306,
        database="mfg_cp_01"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
