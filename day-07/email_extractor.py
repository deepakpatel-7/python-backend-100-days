email = input("Enter your email: ").strip().lower()

parts = email.split("@")


if len(parts)==2 and parts[0] and parts[1]:
    username = parts[0]
    domain = parts[1]

    print("username: ", username)
    print("domain: ", domain)

else:
    print("Invalid email format")    
    