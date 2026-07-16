import os


class Config:
    SECRET_KEY = os.environ.get(
        'SECRET_KEY') or 'super-secret-cloud-bus-pass-key-12345'

    # Use SQLite locally; dynamic database configuration for production deployment (e.g., Postgres on Render)
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        f"sqlite:///{os.path.join(BASE_DIR, 'database', 'bus.db')}"

    SQLALCHEMY_TRACK_MODIFICATIONS = False
