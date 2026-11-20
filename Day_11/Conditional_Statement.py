#Nested if elif else
#if cond:
#   if cond:
#   elif:
#   else:
#else:

#Example Traffic Signal

light = input("Enter the traffic light color (red, yellow, green): ").lower()
vehicle = input("Enter your vehicle type (car, ambulance, police): ").lower()

if "red" == light:
    if "ambulance" == vehicle or "police" == vehicle:
        print("You may go (emergency vehicle).")
    else:
        print("Stop")
elif "yellow" == light:
    print("Ready")
elif "green" == light:
    print("Go")

else:
    print("Invalid light color")

#Example ATM machine

card_inserted = True
pin = 1234
balance = 5000

if card_inserted:
    entered_pin = int(input("Enter the card pin: "))
    if pin == entered_pin:
        amount = int(input("Enter amount to withdraw: "))
        if amount <= balance:
            print("Transaction Successful!")
        else:
            print("Insufficient balance!")
    else:
        print("Invalid card pin")
else:
    print("Please Insert Your Card")