"""Regular expressions practice with the re module.

Run: python regex_practice.py
"""

import re

TEXT = (
    "Order 1042 total Rs 3,500 due 2027-01-05. "
    "Contact shop@example.com or 0300-1234567."
)


def find_dates(text):
    """Return all dates written as YYYY-MM-DD."""
    return re.findall(r"\b\d{4}-\d{2}-\d{2}\b", text)


def find_emails(text):
    """Return all simple email addresses in the text."""
    return re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", text)


def hide_phone_numbers(text):
    """Replace phone numbers like 0300-1234567 with a placeholder."""
    return re.sub(r"\d{4}-\d{7}", "[phone hidden]", text)


def is_valid_order_id(value):
    """An order id is exactly 4 digits, e.g. 1042."""
    return re.fullmatch(r"\d{4}", value) is not None


if __name__ == "__main__":
    print("Dates:", find_dates(TEXT))
    print("Emails:", find_emails(TEXT))
    print("Hidden phone:", hide_phone_numbers(TEXT))
    print("1042 valid order id:", is_valid_order_id("1042"))
    print("10A2 valid order id:", is_valid_order_id("10A2"))
