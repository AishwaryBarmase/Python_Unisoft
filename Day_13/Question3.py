#Keep accepting marks until the user enters -1. At the end, display.
#Number of students
#Total marks
#Highest Marks
#lowest Marks

student_count =0
total_marks = 0
highest = float("-inf")
lowest = float("inf")

while True:
    marks = int(input("Enter marks: "))
    if marks == -1:
        break
    elif marks > highest:
        highest = marks
    elif marks < lowest:
        lowest = marks
    else:
        student_count += 1
        total_marks += marks

print("Total marks: ", total_marks)
print("Average marks: ", total_marks / student_count)
print("Highest: ", highest)
print("Lowest: ", lowest)
