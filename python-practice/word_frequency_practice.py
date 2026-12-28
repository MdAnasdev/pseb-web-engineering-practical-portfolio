"""Word frequency practice: counting words with a dictionary.

Run with:  python word_frequency_practice.py
"""


def count_words(text):
    """Return a dict mapping each lower-cased word to its count."""
    counts = {}
    for raw_word in text.split():
        word = raw_word.strip(".,!?;:").lower()
        if not word:
            continue
        # dict.get(word, 0) starts a new word at 0 instead of raising KeyError.
        counts[word] = counts.get(word, 0) + 1
    return counts


def most_common(counts, limit=3):
    """Return the (word, count) pairs with the highest counts first."""
    return sorted(counts.items(), key=lambda item: item[1], reverse=True)[:limit]


if __name__ == "__main__":
    sentence = "Python is fun, and Python is useful. Learning Python takes practice."
    frequencies = count_words(sentence)

    print("All word counts:")
    for word in sorted(frequencies):
        print(f"  {word}: {frequencies[word]}")

    print("\nMost common words:")
    for word, count in most_common(frequencies):
        print(f"  {word} appears {count} time(s)")
