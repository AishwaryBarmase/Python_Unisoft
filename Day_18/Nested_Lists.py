#Looping through Nested Lists
#Matrixes

Matrix = [[1,2,3], [4,5,6], [7,8,9]]

for row in Matrix:
    for val in row:
        print(val, end=" ")
    print(end = " ")

matrix2 = []
x, y = 10, 40
for row in range(0,3):
    col = []
    for val in range(x, y ,10):
        col.append(val)

    matrix2.append(col)
    x = y
    y += 30

print(matrix2)

matrix3 = [[x for x in range(10, 40, 10)] for y in range(0,3)]
print(matrix3)


#Create nested list using user input
a = []

#Get the number of elements
n= int(input("Enter the number of elements: "))

#Append elements
for i in range(n):
    element = (input(f"Enter the element {i+1}: "))
    a.append(element)

print("List: ", a)



