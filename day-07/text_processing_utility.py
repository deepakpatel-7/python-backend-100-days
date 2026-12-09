text = input("Enter some text: ")

# Clean the text
clean_text = text.strip()

# Convert to lowercase
lower_text = clean_text.lower()

# Count characters and words
character_count = len(clean_text)
words = clean_text.split()
word_count = len(words)

# Reverse the text
reversed_text = clean_text[::-1]

# Count vowels
vowels = "aeiou"
vowel_count = 0

for character in lower_text:
    if character in vowels:
        vowel_count += 1

# Replace spaces with hyphens
hyphen_text = clean_text.replace(" ", "-")

# Display results
print("\n--- TEXT ANALYSIS ---")

print("Original text:", clean_text)
print("Lowercase:", lower_text)
print("Characters:", character_count)
print("Words:", word_count)
print("Reversed:", reversed_text)
print("Vowels:", vowel_count)
print("Hyphenated:", hyphen_text)

if clean_text:
    print("First character:", clean_text[0])
    print("Last character:", clean_text[-1])
else:
    print("No text was entered.")