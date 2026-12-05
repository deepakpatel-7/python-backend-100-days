age = int(input("Enter your age: "))
has_id = input("Do you have id (Yes/No) : ").lower()

if age>=18:
    if has_id == "yes":
        print("You are eligible")
    else:
        print("Bring your id")

else:
    print("You are not eligible")            


