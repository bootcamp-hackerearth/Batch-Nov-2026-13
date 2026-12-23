
from api import create_app

dev_app = create_app("config.DevelopmentConfig")

print("DEVELOPMENT")
print("DEBUG:", dev_app.config["DEBUG"])
print("SECRET_KEY:", dev_app.config["SECRET_KEY"])

qa_app = create_app("config.TestConfig")

print("\nTESTING")
print("TESTING:", qa_app.config["TESTING"])
print("DATABASE_URL:", qa_app.config["DATABASE_URL"])

prod_app = create_app("config.ProductionConfig")

print("\nPRODUCTION")
print("DEBUG:", prod_app.config["DEBUG"])
print("DATABASE_URL:", prod_app.config["DATABASE_URL"])
