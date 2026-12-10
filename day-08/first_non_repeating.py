text = input("Enter a string: ")

frequency = {}

for character in text:

    if character.isspace():
        continue

    if character in frequency:
        frequency[character]+=1

    else:
        frequency[character] = 1

found = False

for character in text:

    if not character.isspace() and frequency[character] == 1:
        print("First non-repeating character:", character)
        found = True
        break

if not found:
    print("No non-repeating character found.") 
