
from api import create_app

def test_health_route():

    app = create_app()

    # Create a test client
    client = app.test_client()

    # Send GET request to health route
    response = client.get("/health")

    # Check status code
    assert response.status_code == 200

    # Check JSON response
    assert response.get_json() == {"status": "ok"}
