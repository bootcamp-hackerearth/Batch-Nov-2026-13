
from api import create_app

app = create_app()
client = app.test_client()

print("Testing trainee route:")
client.get("/api/v1/trainees")

print("\nTesting batches route:")
client.get("/api/v1/batches")
