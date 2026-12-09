text = input("Enter a sentence: ").lower()

vowels = "aeiou"
count = 0

for character in text:
    if character in vowels:
        count+=1

print(count)        