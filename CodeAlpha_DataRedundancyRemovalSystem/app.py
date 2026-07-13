from __future__ import annotations

from flask import Flask

from routes import bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY="change-this-secret-key-in-production",
        DATABASE_PATH="instance/data_redundancy.db",
        RECORDS_PER_PAGE=8,
    )
    app.register_blueprint(bp)
    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
