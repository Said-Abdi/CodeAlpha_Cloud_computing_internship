from datetime import datetime
from extensions import db  # <--- Halkan ka beddel
from app import db


class Booking(db.Model):
    __tablename__ = 'bookings'

    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(db.String(100), unique=True,
                          nullable=False)  # Unique Secure Hash/ID
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    bus_id = db.Column(db.Integer, db.ForeignKey('buses.id'), nullable=False)
    passenger_name = db.Column(db.String(150), nullable=False)
    # General, Student, Senior
    passenger_type = db.Column(db.String(50), nullable=False)
    # Automatically calculated price
    final_price = db.Column(db.Float, nullable=False)
    booking_date = db.Column(db.DateTime, default=datetime.utcnow)
