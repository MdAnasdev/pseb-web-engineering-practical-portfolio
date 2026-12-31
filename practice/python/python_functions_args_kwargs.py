"""Practice: function arguments in Python.

Covers positional arguments, default values, *args, **kwargs,
and keyword-only arguments.
"""


def greet(name, greeting="Assalam-o-Alaikum"):
    """Return a greeting; greeting has a default value."""
    return f"{greeting}, {name}!"


def total(*numbers):
    """Sum any number of positional arguments collected into a tuple."""
    return sum(numbers)


def describe(**details):
    """Collect keyword arguments into a dictionary and format them."""
    return ", ".join(f"{key}={value}" for key, value in details.items())


def discounted_price(price, *, percent):
    """percent is keyword-only because it comes after *."""
    return price - (price * percent / 100)


if __name__ == "__main__":
    assert greet("Anas") == "Assalam-o-Alaikum, Anas!"
    assert greet("Anas", greeting="Hello") == "Hello, Anas!"
    assert total(10, 20, 30) == 60
    assert total() == 0
    assert describe(city="Bahawalpur", course="Web Engineering") == (
        "city=Bahawalpur, course=Web Engineering"
    )
    assert discounted_price(1000, percent=10) == 900.0
    print(greet("Anas"))
    print("Total:", total(10, 20, 30))
    print(describe(city="Bahawalpur", course="Web Engineering"))
    print("Discounted price:", discounted_price(1000, percent=10))
    print("All checks passed.")
