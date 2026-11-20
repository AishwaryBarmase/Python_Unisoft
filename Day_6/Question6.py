#A student passes a basic eligibility check if they have completed the assignment
#And have attended the required classes.

Student_Assignment_Status = input("Have you submitted the assignment ( Yes / No): ")
Student_Attendance = int(input("Enter your attendance value: "))

print("Student passes the basic criteria: ")
print(Student_Assignment_Status == "Yes" or Student_Attendance >= 75)