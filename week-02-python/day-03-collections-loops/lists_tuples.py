
# Lists and Tuples

# List
students = ["Ayesha", "Sara", "Ali", "Ahmed"]

print("Students:", students)
print("First Student:", students[0])

students.append("Zara")
print("After Adding:", students)

students.remove("Ali")
print("After Removing:", students)

students.sort()
print("Sorted List:", students)

# Tuple
courses = ("Python", "HTML", "CSS", "Django")

print("\nCourses:", courses)
print("First Course:", courses[0])
print("Total Courses:", len(courses))

# Tuple unpacking
course1, course2, course3, course4 = courses

print("\nCourse Details:")
print(course1)
print(course2)
print(course3)
print(course4)
