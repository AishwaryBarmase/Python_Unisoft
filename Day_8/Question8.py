#Catgorize customer if customerf spent more than 50000 the  premium otherwise standard

spent = float(input("Enter total amount spent: "))

if spent>=50000:
    print("Customer is Premium Member")
else:
    print("Customer is Standard Member")