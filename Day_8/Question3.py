#WAP to take temperature value as a user input, if the temperature falls between
#30 and 42 then print Good but hot temperature
temperature = float(input("Enter the temperature: "))
if 30<=temperature<=42:
    print("Good, but hot temperature")
else:
    print("Not good temperature")
print("\n")


#Let's take a relax brake from work. If the day is Saturday or Sunday then weekend and chill.
day = input("Enter the day: ")
if "Saturday" == day or "Sunday"== day:
    print("Weekdend, Relax and Chill")
else:
    print(day, "WeekDay, Work")