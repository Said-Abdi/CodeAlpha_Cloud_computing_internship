import os
from flask import Flask, redirect, url_for
from flask_login import LoginManager
from config import Config
from extensions import db  # <--- Halkan ka soo dhoofso db

# Login manager instance
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Ku xir db iyo login_manager-ka app-ka
    db.init_app(app)
    login_manager.init_app(app)

    # Soo dhoofso Blueprints
    from routes.auth import auth_bp
    from routes.booking import booking_bp
    from routes.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(booking_bp)
    app.register_blueprint(admin_bp)

    @app.route('/')
    def index():
        return redirect(url_for('auth.login'))

    @login_manager.user_loader
    def load_user(user_id):
        from models.user import User
        return db.session.get(User, int(user_id))

    # Samee galka database-ka oo dhis jadwalka (Tables)
    with app.app_context():
        db_dir = os.path.join(app.root_path, 'database')
        if not os.path.exists(db_dir):
            os.makedirs(db_dir)

        # Soo dhoofso moodallada si SQLAlchemy uu u ogaado jiritaankooda
        from models.user import User
        from models.bus import Bus
        from models.booking import Booking

        db.create_all()
        seed_data()  # Mar haddii uu app_context furan yahay halkan toos u wac

    return app


def seed_data():
    """Initializes default buses to showcase on deployment"""
    from models.bus import Bus
    if Bus.query.first() is None:
        default_buses = [
            Bus(bus_number="Express-A1", route_from="Mogadishu", route_to="Hargeisa",
                base_price=50.00, capacity=30, available_seats=30),
            Bus(bus_number="Direct-B2", route_from="Garowe", route_to="Bosaso",
                base_price=25.00, capacity=40, available_seats=40),
            Bus(bus_number="Coastal-C3", route_from="Kismayo", route_to="Mogadishu",
                base_price=35.00, capacity=25, available_seats=25)
        ]
        db.session.add_all(default_buses)
        db.session.commit()


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
