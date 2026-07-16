from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models.booking import Booking
from models.bus import Bus
from app import db

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/admin')
@login_required
def admin_dashboard():
    # Role gatekeeping
    if current_user.role != 'admin':
        flash('Admin access only!', 'danger')
        return redirect(url_for('booking.dashboard'))

    bookings = Booking.query.all()
    buses = Bus.query.all()
    return render_template('admin.html', bookings=bookings, buses=buses)


@admin_bp.route('/admin/add-bus', methods=['POST'])
@login_required
def add_bus():
    if current_user.role != 'admin':
        flash('Unauthorized access!', 'danger')
        return redirect(url_for('booking.dashboard'))

    bus_number = request.form.get('bus_number')
    route_from = request.form.get('route_from')
    route_to = request.form.get('route_to')
    base_price = float(request.form.get('base_price'))
    capacity = int(request.form.get('capacity'))

    new_bus = Bus(
        bus_number=bus_number,
        route_from=route_from,
        route_to=route_to,
        base_price=base_price,
        capacity=capacity,
        available_seats=capacity
    )

    db.session.add(new_bus)
    db.session.commit()

    flash('New Bus added successfully!', 'success')
    return redirect(url_for('admin.admin_dashboard'))
