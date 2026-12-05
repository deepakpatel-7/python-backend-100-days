saved_username = "deepakpatel7"
saved_password = "python123"

username = input("Enter your username:")
password  = input("Enter your password:")


if username==saved_username and password == saved_password:
    print("Login Successfull")

elif username==saved_username:
    print("Invalid password")

else:
    print("Invalid username")
        
