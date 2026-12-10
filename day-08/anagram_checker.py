first = input("Enter the first word: ")
second = input("Enter the second word: ")

first_clean = ""
second_clean = ""

for character in first:
    if character.isalnum():
        first_clean += character.lower()

for character in second:
    if character.isalnum():
        second_clean+=character.lower()

if sorted(first_clean)==sorted(second_clean):
    print("The strings are anagrams!")
else:
    print("The strings are not anagrams.")        

