#ATM Machine using while loop
balance = 50000
while True:
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check balance")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            amt = int(input("Enter amount: "))
            balance = balance + amt
        case 2:
            amt = int(input("Enter amount: "))
            if amt <= balance:
                balance = balance - amt
            else:
                print("Insufficient balance")
        case 3:
            print("Balance left: ", balance)
        case 4:
            break
        case _:
            print("Invalid choice")