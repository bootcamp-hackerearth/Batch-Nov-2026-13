
from api import create_app
from flask import url_for

app = create_app()

with app.test_request_context():
    trainee_url = url_for(
        "trainees.get_trainee",
        trainee_id=7
    )

    print(trainee_url)
