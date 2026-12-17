
# Python Loops

# For loop
print("FOR LOOP")
for number in range(1, 6):
    print(number)

# While loop
print("\nWHILE LOOP")
count = 1

while count <= 5:
    print("Count:", count)
    count += 1

# Loop through a list
print("\nITERATING THROUGH A LIST")
subjects = ["Python", "Database", "Web Engineering"]

for subject in subjects:
    print(subject)

# Break statement
print("\nBREAK STATEMENT")
for number in range(1, 10):
    if number == 5:
        break
    print(number)

# Continue statement
print("\nCONTINUE STATEMENT")
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
