"""Python exception handling practice.

Covers try/except/else/finally, catching specific errors,
and raising ValueError for invalid input.
"""


def safe_divide(numerator, denominator):
    try:
        result = numerator / denominator
    except ZeroDivisionError:
        return "Cannot divide by zero."
    except TypeError:
        return "Both values must be numbers."
    else:
        return result


def parse_age(text):
    try:
        age = int(text)
        if age < 0:
            raise ValueError("age cannot be negative")
    except ValueError as error:
        return f"Invalid age: {error}"
    else:
        return f"Age recorded: {age}"
    finally:
        print("Age check finished.")


if __name__ == "__main__":
    print(safe_divide(20, 4))
    print(safe_divide(20, 0))
    print(safe_divide(20, "four"))
    print(parse_age("21"))
    print(parse_age("-3"))
    print(parse_age("abc"))
