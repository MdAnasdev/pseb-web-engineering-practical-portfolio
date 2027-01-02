"""Python dataclasses practice.

Dataclasses generate __init__, __repr__ and __eq__ from field
annotations, so small data-holding classes need less boilerplate.
"""

from dataclasses import dataclass, field


@dataclass
class Course:
    title: str
    lessons: int
    tags: list = field(default_factory=list)

    @property
    def summary(self) -> str:
        return f"{self.title}: {self.lessons} lessons"


def main() -> None:
    django = Course("Django REST", 12, ["api", "python"])
    sql = Course("SQL Basics", 8)
    print(django)
    print(django.summary)
    print(sql.summary)
    print("Same title?", django == Course("Django REST", 12, ["api", "python"]))


if __name__ == "__main__":
    main()
