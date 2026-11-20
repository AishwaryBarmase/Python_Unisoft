#Match Case
#Variable
#Match Variable:
#   Case 1:
#   Case 2:
#   Case N:
#   Case _:   # This is the default case

day = int(input("Enter day: "))      #day = input("Enter day: ")

match day:
    case 1:                         #case "1":
        print("Monday")             #   print("Monday")
    case 2:                         #case "2":
        print("Tuesday")            #   print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case 8:
        print("Invalid Day")