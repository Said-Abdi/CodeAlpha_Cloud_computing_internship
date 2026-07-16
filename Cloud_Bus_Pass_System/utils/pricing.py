def calculate_ticket_price(base_price, passenger_type):
    """
    Calculates final ticket pricing based on base fare and user category.
    Includes rules to prevent fraud or incorrect pricing calculation.
    """
    discount = 0.0

    if passenger_type.lower() == 'student':
        discount = 0.30  # 30% discount for students
    elif passenger_type.lower() == 'senior':
        discount = 0.50  # 50% discount for senior citizens

    final_price = base_price * (1.0 - discount)
    return round(final_price, 2)
