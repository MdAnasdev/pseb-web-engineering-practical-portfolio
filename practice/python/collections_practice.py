"""Practice with collections.Counter and collections.defaultdict.

Counter counts how often each item appears.
defaultdict supplies a default value for a missing key, which makes
grouping items simpler than checking `if key not in dict` each time.
"""

from collections import Counter, defaultdict


def word_frequencies(sentence):
    words = sentence.lower().split()
    return Counter(words)


def group_students_by_course(enrolments):
    grouped = defaultdict(list)
    for student, course in enrolments:
        grouped[course].append(student)
    return dict(grouped)


def main():
    counts = word_frequencies("python is fun and python is useful")
    print("Word counts:", dict(counts))
    print("Most common:", counts.most_common(2))

    enrolments = [
        ("Ali", "Python"),
        ("Sara", "SQL"),
        ("Usman", "Python"),
        ("Fatima", "Django"),
        ("Bilal", "SQL"),
    ]
    for course, students in group_students_by_course(enrolments).items():
        print(course, "->", ", ".join(students))


if __name__ == "__main__":
    main()
