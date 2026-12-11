REFRESHMENT_PRICES = {"Basic": 2.00, "Standard": 3.50, "Premium": 5.00}
ROOM_FEES = {"Campus room": 0.00, "Community room": 40.00}


def calculate_event_cost(attendees, package, room):
    unit_price = REFRESHMENT_PRICES[package]
    subtotal = round(attendees * unit_price, 2)

    # The discount only applies to events with 50 or more attendees.
    if attendees >= 50:
        discount = round(subtotal * 0.10, 2)
    else:
        discount = 0.00

    # The room fee stays the same regardless of attendance.
    room_fee = ROOM_FEES[room]
    total = round(subtotal - discount + room_fee, 2)

    return {
        "subtotal": subtotal,
        "discount": discount,
        "room_fee": room_fee,
        "total": total
    }


def budget_balance(budget, total):
    return round(budget - total, 2)