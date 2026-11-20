# A university stores student results as nested tuples:
# students = (("Amit", (78, 85, 92, 67)),("Neha", (91, 88, 95, 90)),
# ("Rahul", (32, 75, 80, 68)), ("Priya", (65, 70, 72, 81)),
# ("Karan", (88, 35, 91, 76)))
#
# Each student has marks in four subjects.
#
# Tasks:
# - Calculate each student's total, percentage and grade.
# - If any subject mark is below 35, mark the student as failed.
# - Find the student with the highest percentage among students who passed.
# - Display students who failed in at least one subject.
# - Rank all students by percentage without modifying the original tuple.

students = (("Amit",(78, 85, 92, 67)), ("Neha", (91, 88, 95, 90)),("Rahul", (32, 75, 80, 68)), ("Priya", (65, 70, 72, 81)),("Karan", (88, 35, 91, 76)))

all_data = []
marks = []
total_subjects = len(students[0][1])
for i in range(len(students)):
    all_data.append([students[i][0]])
    marks.append(students[i][1])
    st1 = marks[[i][0]]
    new1 = list(st1)

    total = 0
    for j in st1:
        if j<35:
            all_data[[i][0]].append("Fail")
            break
        else:
            total += j
    all_data[[i][0]].append(total)
    percentage = int(total / len(new1))
    all_data[[i][0]].append(percentage)
    if percentage >=90:
        all_data[[i][0]].append("A")
    elif percentage >=75:
        all_data[[i][0]].append("B")
    elif percentage >=60:
        all_data[[i][0]].append("C")
    elif percentage >=40:
        all_data[[i][0]].append("D")
    else:
        all_data[[i][0]].append("F")

print(all_data)
print("\n")
for i in range(len(all_data)):
    print(f"Student Name: {all_data[i][0]}")
    print(f"Total Marks: {all_data[i][1]}")
    print(f"Percentage: {all_data[i][2]}")
    print(f"Grade: {all_data[i][3]}")
    print("\n")

all_data.sort(key= lambda x: x[2], reverse = True)
print(all_data)
