#WAP that calculates an electricity bill based on the units consumed.
# Upto 100 = Rs. 5/unit
#101 - 200 units = Rs. 7/unit
#Above 200 units = Rs. 10
#If the bill exceeds Rs.2000, add a 5% surcharge
while True:
    try:

            def calculatebill(unit):
                if unit <= 100:
                    bill = unit * 25

                elif 100 < unit <=200:
                    bill = unit * 37

                else:
                    bill = unit * 10


                return bill if bill < 2000 else (bill+ (bill * 0.05))

            print(calculatebill(int(input("Enter the bill: "))))

    except ValueError:
        print("Enter Valid Units")