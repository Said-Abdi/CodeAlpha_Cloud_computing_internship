import uuid


def generate_unique_ticket_id():
    """Generates a secure, readable, unique ticket transaction code."""
    unique_suffix = uuid.uuid4().hex[:8].upper()
    return f"BUS-PASS-{unique_suffix}"
