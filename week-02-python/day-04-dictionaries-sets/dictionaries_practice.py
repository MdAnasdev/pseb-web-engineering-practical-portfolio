"""Dictionary and set practice: count words and find unique tags."""

sentence = "django python django web python django"
word_counts = {}
for word in sentence.split():
    word_counts[word] = word_counts.get(word, 0) + 1

print("Word counts:", word_counts)
print("Most frequent:", max(word_counts, key=word_counts.get))

tags = {"python", "django", "web", "python", "sql"}
print("Unique tags:", sorted(tags))
print("Has django:", "django" in tags)
