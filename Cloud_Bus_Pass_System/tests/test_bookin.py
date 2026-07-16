import pytest
from utils.pricing import calculate_ticket_price
from utils.ticket_generator import generate_unique_ticket_id


def test_ticket_pricing_logic():
    """Verify system pricing calculations prevent manual injection/fraud."""
    base_fare = 100.00

    # Assert ticket-reduction yields correct output
    assert calculate_ticket_price(base_fare, 'Student') == 70.00
    assert calculate_ticket_price(base_fare, 'Senior') == 50.00
    assert calculate_ticket_price(base_fare, 'General') == 100.00


def test_unique_ticket_ids():
    """Verify generated ticket identifier uniqueness constraints."""
    id_1 = generate_unique_ticket_id()
    id_2 = generate_unique_ticket_id()

    assert id_1 != id_2
    assert "BUS-PASS-" in id_1
