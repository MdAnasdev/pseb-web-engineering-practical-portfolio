"""Small Python function practice example.

Added on 26 Dec 2026 as part of PSEB web engineering practice.
"""


def calculate_total(price, quantity, discount_percent=0):
    """Return the total after applying an optional percentage discount."""
    subtotal = price * quantity
    discount = subtotal * discount_percent / 100
    return subtotal - discount


if __name__ == "__main__":
    total = calculate_total(price=500, quantity=3, discount_percent=10)
    print(f"Total after discount: {total:.2f}")
