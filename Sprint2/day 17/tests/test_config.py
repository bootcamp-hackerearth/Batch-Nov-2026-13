import os
import pytest
from app import create_app

def test_all_configurations():
    dev = create_app("development")
    test = create_app("testing")
    prod = create_app("production")

    assert dev.config["DEBUG"] is True
    assert test.config["TESTING"] is True
    assert prod.config["DEBUG"] is False
    assert test.config["DATABASE_URL"] == "sqlite:///:memory:"

def test_production_requires_database_url(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)

    with pytest.raises(KeyError):
        create_app("production")
