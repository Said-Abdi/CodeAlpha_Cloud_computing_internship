from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models.bus import Bus
from models.booking import Booking
from utils.pricing import calculate_ticket_price
from utils.ticket_generator import generate_unique_ticket_id
from app import db

booking_bp = Blueprint('booking', __name__)


@booking_bp.route('/dashboard')
@login_required
def dashboard():
    buses = Bus.query.all()
    user_bookings = Booking.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', buses=buses, bookings=user_bookings)


@booking_bp.route('/book/<int:bus_id>', methods=['GET', 'POST'])
@login_required
def book_pass(bus_id):
    bus = Bus.query.get_or_404(bus_id)

    if request.method == 'POST':
        passenger_name = request.form.get('passenger_name')
        passenger_type = request.form.get('passenger_type')

        # Guard clause: Verify seat capacity
        if bus.available_seats <= 0:
            flash('Sorry! No seats left on this bus.', 'danger')
            return redirect(url_for('booking.dashboard'))

        # Secure server-side price calculation (prevents UI price manipulation)
        final_price = calculate_ticket_price(bus.base_price, passenger_type)
        ticket_id = generate_unique_ticket_id()

        new_booking = Booking(
            ticket_id=ticket_id,
            user_id=current_user.id,
            bus_id=bus.id,
            passenger_name=passenger_name,
            passenger_type=passenger_type,
            final_price=final_price
        )

        # Update seat capacity safely
        bus.available_seats -= 1

        db.session.add(new_booking)
        db.session.commit()

        flash('Bus Pass Booked Successfully!', 'success')
        return redirect(url_for('booking.ticket', booking_id=new_booking.id))

    return render_template('booking.html', bus=bus)


@booking_bp.route('/ticket/<int:booking_id>')
@login_required
def ticket(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    # Security block: prevent access to other users' tickets
    if booking.user_id != current_user.id and current_user.role != 'admin':
        flash('Unauthorized access!', 'danger')
        return redirect(url_for('booking.dashboard'))
    return render_template('ticket.html', booking=booking)
