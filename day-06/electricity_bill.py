units = int(input("Enter your Electricity units: "))

if units<0:
    print("Invalid units")

elif units <= 100:
    bill = units*1.50
    print("Your Bill",bill)

elif units <= 200:
    bill = (100 * 1.50) + ((units - 100) * 2.50)
    print("Your Bill",bill)

else:
    bill = (
        (100 * 1.50)
        + (100 * 2.50)
        + ((units - 200) * 4.00)
    )
    print("Your bill:", bill)    




