marks = int(input("Enter your marks: "))

if marks<0 or marks>100:
    print("Invalid marks")

elif marks>=90:
    print("Excellent : Grade A")

elif marks>=60:
    print("Good : Grade B")

elif marks>=40:
    print("Grade c : Pass")  

else:
    print("Fail")
