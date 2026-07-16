import pytest
from app import create_app, db
from models.user import User


@pytest.fixture
def app_instance():
    # Setup test Flask app state
    app = create_app()
    app.config['TESTING'] = True
    # Use completely clean temporary db for tests
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


def test_password_hashing(app_instance):
    """Test user passwords encrypt securely to prove high reliability data protection."""
    user = User(username='test_user', email='test@app.com')
    user.set_password('mySecurePwd123')

    assert user.password_hash != 'mySecurePwd123'
    assert user.check_password('mySecurePwd123') is True
    assert user.check_password('wrong_password') is False
