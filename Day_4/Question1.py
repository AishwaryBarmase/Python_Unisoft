name = input("Enter your name: ")
Salary = int(input("Enter your salary: "))
YOJ = int(input("Enter Year of Joining: "))

NewYear = int(input("New year to calculate salary: "))
years = NewYear - YOJ

newSalary = Salary + (20000 * years )


print("Helllo,", name)
print("Your salary after 5 Years in ", NewYear, "is", newSalary)