text = input("Enter a string: ")

cleaned_text = ""

for character in text:
    if character.isalnum():
        cleaned_text+=character.lower()

reversed_text = cleaned_text[::1]

if cleaned_text == reversed_text:
    print("It is palindrome")

else:
    print("It is not palindrome")    

