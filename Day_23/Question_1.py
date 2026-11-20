#Calculate Total Marks: A teacher has marks for five subjects.
#Find the total and average marks.

marks = [80, 90, 78, 92, 88]
total = 0
for i in marks:
    total += i

avg = total / len(marks)
print("Total Marks: ", total)
print("Average Marks: ", avg)

