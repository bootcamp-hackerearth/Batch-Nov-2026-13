
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return {"message": "Testing Flask without debug mode!"}


# Experiment:
# With --debug, Flask automatically reloads when code changes.
# Without --debug, automatic reloading is disabled.
# I had to stop and restart the server to see my changes.