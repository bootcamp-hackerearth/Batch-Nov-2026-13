import pytest
from app import create_app, db
from api.models import Trainee, Batch

@pytest.fixture()
def app():
    app=create_app("config.TestConfig")
    with app.app_context():
        db.drop_all()
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()
        db.engine.dispose()

@pytest.fixture()
def client(app):
    return app.test_client()
