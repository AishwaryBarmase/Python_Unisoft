#WAP to calculate interest take principal amount, time, rate as float

principal = float(input("Enter the principal: "))
time = float(input("Enter the time: "))
rate = float(input("Enter the rate: "))


interest = round((principal * time / rate), 2)

newPrincipal = round((principal + interest), 2)

print("Your total interest for: ", time,"Months", "is: ", interest, "and total amount to pay is: ", newPrincipal)

