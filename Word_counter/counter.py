# Program to count words in a text file
# 1. Ask the user for the path to a text file.
# 2. Read the contents of the file.
file_path = input("Enter the path to a text file: ")
try:
    with open(file_path, 'r') as file:
        text = file.read()
        words = text.split()
        print(f"Total number of words: {len(words)}")
except FileNotFoundError:
    print("File not found. Please try again.")
    exit()
# 3. Separate content into words
import re
from collections import Counter

words = re.findall(r"\w+", text.lower())
total_words = len(words)

# 4. Count total number of words.
print(f"Total words: {total_words}")

# 5. Display the 10 most frequent words and their count.

most_common = Counter(words).most_common(10)
print("Most frequent words:")
for word, freq in most_common:
    print(f"{word}: {freq}")



