
# Name: Dhananjay Kumar
# Roll Number: RU-25-10457
# Unit: 1
# Question: 1.2

import string

paragraph = input("Enter a paragraph: ")
password = input("Enter a password: ")

words = paragraph.split()

print("\n===== TEXT REPORT =====")

print("Word Count:", len(words))
print("Sentence Count:", sum(paragraph.count(x) for x in ".!?"))

uppercase = sum(c.isupper() for c in paragraph)
lowercase = sum(c.islower() for c in paragraph)
digits = sum(c.isdigit() for c in paragraph)
spaces = sum(c.isspace() for c in paragraph)
special = sum(not c.isalnum() and not c.isspace()
              for c in paragraph)

print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

print("\nPalindrome Words:")
for word in words:
    clean = word.strip(string.punctuation).lower()
    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)

print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

print("\n\nMasked Preview:")
print(paragraph[:3] + "*" * max(0, len(paragraph) - 3))

print("\n===== PASSWORD SECURITY =====")

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and
    any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(c in string.punctuation for c in password),
    not any(c.isspace() for c in password)
]

names = [
    "Minimum 10 characters",
    "Uppercase and lowercase",
    "At least one digit",
    "At least one special symbol",
    "No spaces"
]

score = 0

for name, result in zip(names, rules):
    print(name, ":", "Passed" if result else "Failed")
    if result:
        score += 1

print("Password Strength:", score, "/ 5")
