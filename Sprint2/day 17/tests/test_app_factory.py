from app import create_app

def test_independent_app_instances():
    app1 = create_app({"TESTING": True, "SECRET_KEY": "first"})
    app2 = create_app({"TESTING": False, "SECRET_KEY": "second"})

    assert app1.config["TESTING"] is True
    assert app2.config["TESTING"] is False
    assert app1.config["SECRET_KEY"] == "first"
    assert app2.config["SECRET_KEY"] == "second"
    assert app1 is not app2
