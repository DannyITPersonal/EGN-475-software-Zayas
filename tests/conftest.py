import pytest

from werkzeug.security import generate_password_hash

from app import app as flask_app
import db


@pytest.fixture
def app(tmp_path):
    flask_app.config.update(
        TESTING=True,
        DATABASE=str(tmp_path / "test.sqlite"),
    )

    with flask_app.app_context():
        db.init_db()
        database = db.get_db()
        database.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
            ("ana", generate_password_hash("test-pass"), "customer"),
        )
        database.execute(
            "UPDATE users SET password_hash = ? WHERE username = ?",
            (generate_password_hash("test-pass"), "admin"),
        )
        database.commit()

    yield flask_app


@pytest.fixture
def client(app):
    return app.test_client()


def login(client, username, password="test-pass"):
    return client.post(
        "/login",
        data={"username": username, "password": password},
        follow_redirects=False,
    )
