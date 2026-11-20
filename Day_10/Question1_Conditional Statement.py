##Tak Recharge amount
# Rs. 199 -> "28 Days / 1.5GB per day"
# Rs. 299 -> "28 Days / 2GB per day"
# Rs. 399 -> "56 Days / 1.5GB per day"
# Rs. 599 -> "84 Days / 2Gb per day"
# Anything else - > "invalid recharge "

while True:
        amt = int(input("Enter the recharge amount(Rs.199, Rs.299, Rs.399, Rs.599): "))
        yes = "No"
        if 199 == amt:
            print("28 Days / 1.5GB per day")
            yes = input("Enter Yes to recharge: ").capitalize()
        elif 299 == amt:
            print("28 Days / 2GB per day")
            yes = input("Enter Yes to recharge: ").capitalize()
        elif 399 == amt:
            print("56 Days / 1.5Gb per day")
            yes = input("Enter Yes to recharge: ").capitalize()
        elif 599 == amt:
            print("84 Days / 2GB per day")
            yes = input("Enter Yes to recharge: ").capitalize()
        else:
            print("Invalid recharge amount. Please try another amount")
        if yes == "Yes":
            break




