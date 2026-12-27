"""List comprehension practice: filter and transform marks data."""

marks = [45, 78, 92, 60, 35, 88, 71]

passed = [m for m in marks if m >= 50]
print("Passed marks:", passed)
print("Passed count:", len(passed), "of", len(marks))

# Add 5 grace marks, capped at 100
with_grace = [min(m + 5, 100) for m in marks]
print("With grace:", with_grace)

# Grade labels using a conditional expression inside a comprehension
grades = ["A" if m >= 80 else "B" if m >= 60 else "C" if m >= 50 else "F" for m in marks]
print("Grades:", grades)

# Squares of even numbers only
evens_squared = [n * n for n in range(1, 11) if n % 2 == 0]
print("Even squares:", evens_squared)
