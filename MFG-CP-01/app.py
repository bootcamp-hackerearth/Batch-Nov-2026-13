
import os

from flask import Flask
from sqlalchemy import URL
from extensions import db


def create_app():
    app = Flask(__name__)

    database_url = URL.create(
        drivername="mysql+pymysql",
        username="root",
        password=os.environ.get("DB_PASSWORD"),
        host="localhost",
        port=3306,
        database="mfg_cp_01"
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
