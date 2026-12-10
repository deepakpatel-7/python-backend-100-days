text = input("Enter a string: ")

frequency = {}

for character in text:
    if character.isspace():
        continue

    if character in frequency:
        frequency[character]+=1

    else:
        frequency[character] = 1

print("\nCharacter Frequency:")

for character, count in frequency.items():
    print(character, ":", count)            

