"""Practice saving and loading data with JSON files.

The script writes a small list of students to a JSON file next to this
script, reads it back, adds one more student, and saves the updated list.
Run it with: python json_file_handling_practice.py
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.json")


def save_students(students, path=DATA_FILE):
    """Write a list of student dictionaries to a JSON file."""
    with path.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=2)


def load_students(path=DATA_FILE):
    """Read the student list back from a JSON file."""
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def main():
    students = [
        {"name": "Ali", "course": "Python", "marks": 85},
        {"name": "Sara", "course": "Django", "marks": 92},
    ]

    save_students(students)
    print(f"Saved {len(students)} students to {DATA_FILE.name}")

    loaded = load_students()
    loaded.append({"name": "Bilal", "course": "SQL", "marks": 78})
    save_students(loaded)

    print("Students after adding one more:")
    for student in load_students():
        print(f"- {student['name']}: {student['course']} ({student['marks']} marks)")

    average = sum(s["marks"] for s in loaded) / len(loaded)
    print(f"Average marks: {average:.1f}")


if __name__ == "__main__":
    main()
