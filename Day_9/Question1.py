#WAP to find the Grade of student
#If less than 50 Fail
#If greater than 50 Grade C
#If greater than 75 Grade B
#If greater than 90 Grade A


while True:
    try:
        marks = int(input("Enter your marks: "))

        if marks > 100:
            print("Invalid marks. Please try again")
            break
        elif marks >= 90:
            print("Grade A")

        elif marks >= 75:
            print("Grade B")

        elif marks >= 50:
            print("Grade C")

        else:
            print("Failed")

        break

    except ValueError:
        print("Enter Valid Marks")
