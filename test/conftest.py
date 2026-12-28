import os

# Set before the app is imported, so tests never connect to the real database.
os.environ["DATABASE_URL"] = "sqlite://"
os.environ["SECRET_KEY"] = "test-only-secret-key"
