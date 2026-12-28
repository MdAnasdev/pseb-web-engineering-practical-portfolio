"""Practice with enumerate() and zip() in Python."""

# enumerate() gives each item together with its position.
# start=1 makes the counting begin at 1 instead of 0.
topics = ["HTML", "CSS", "Python", "Django"]

print("Course topics:")
for number, topic in enumerate(topics, start=1):
    print(f"{number}. {topic}")

# zip() pairs up items from two lists, position by position.
students = ["Ali", "Sara", "Bilal"]
scores = [85, 92, 78]

print("\nStudent scores:")
for student, score in zip(students, scores):
    print(f"{student}: {score}")

# zip() stops at the shorter list, so extra items are ignored.
products = ["Keyboard", "Mouse", "Monitor"]
prices = [2500, 1200]

print("\nProducts with prices:")
for product, price in zip(products, prices):
    print(f"{product} - Rs. {price}")

# Combining both: a numbered list of paired values.
print("\nNumbered results:")
for number, (student, score) in enumerate(zip(students, scores), start=1):
    print(f"{number}. {student} scored {score}")
