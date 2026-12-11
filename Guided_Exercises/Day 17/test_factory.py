
from api import create_app

# Create two different configurations
config1 = {
    "SECRET_KEY": "first-secret",
    "DEBUG": True
}

config2 = {
    "SECRET_KEY": "second-secret",
    "DEBUG": False
}

# Create two independent Flask applications
app1 = create_app(config1)
app2 = create_app(config2)

# Print configurations
print("App 1 SECRET_KEY:", app1.config["SECRET_KEY"])
print("App 1 DEBUG:", app1.config["DEBUG"])

print("App 2 SECRET_KEY:", app2.config["SECRET_KEY"])
print("App 2 DEBUG:", app2.config["DEBUG"])

# Change App 1 configuration
app1.config["SECRET_KEY"] = "changed-secret"

# Check whether App 2 changed
print("After changing App 1:")
print("App 1 SECRET_KEY:", app1.config["SECRET_KEY"])
print("App 2 SECRET_KEY:", app2.config["SECRET_KEY"])


# PROOF:
# App 1 SECRET_KEY = changed-secret
# App 2 SECRET_KEY = second-secret
#
# Changing App 1 configuration did not affect App 2.
# Therefore, create_app() creates independent applications.