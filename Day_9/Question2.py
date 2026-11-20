#WAP to build traffic signal


Signal = input("Enter Signal Color: Red, Orange, Green: ").capitalize()

if Signal == "Red":
    print("\nStop and Wait")

elif Signal == "Orange":
    print("\nReady to Go")

elif Signal == "Green":
    print("\nGo")
else:
    print("\nInvalid Signal Color")
