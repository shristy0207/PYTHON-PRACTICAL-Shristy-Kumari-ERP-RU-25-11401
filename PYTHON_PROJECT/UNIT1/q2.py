
# Name:
# Roll No:
# Unit: 1
# Question: 1.2

paragraph = input("Enter a paragraph: ")
password = input("Enter a password: ")

words = paragraph.split()

sentences = [
    s for s in paragraph.replace("!", ".").replace("?", ".").split(".")
    if s.strip()
]

upper = sum(c.isupper() for c in paragraph)
lower = sum(c.islower() for c in paragraph)
digits = sum(c.isdigit() for c in paragraph)
spaces = sum(c.isspace() for c in paragraph)
special = sum(
    not c.isalnum() and not c.isspace()
    for c in paragraph
)

print("\n--- TEXT REPORT ---")

print("Word Count:", len(words))
print("Sentence Count:", len(sentences))
print("Character Count:", len(paragraph))
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

palindrome = []

for word in words:
    clean = word.strip(".,!?;:").lower()

    if len(clean) > 1 and clean == clean[::-1]:
        palindrome.append(clean)

print("Palindrome Words:", palindrome)

reversed_words = [word[::-1] for word in words]

print("Reversed Words:", reversed_words)

# Masked preview
def mask_text(text):
    if len(text) <= 4:
        return "*" * len(text)

    return text[:2] + "*" * (len(text) - 4) + text[-2:]

print("Masked Preview:", mask_text(paragraph))

# Password checking
rules = [
    len(password) >= 10,
    any(c.isupper() for c in password)
    and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace()
        for c in password),
    not any(c.isspace() for c in password)
]

labels = [
    "Minimum 10 characters",
    "Uppercase and lowercase",
    "Contains digit",
    "Contains special symbol",
    "No spaces"
]

print("\n--- PASSWORD REPORT ---")

for label, result in zip(labels, rules):
    print(label, ":", "PASS" if result else "FAIL")

score = sum(rules)

print("Password Strength:", score, "/ 5")
