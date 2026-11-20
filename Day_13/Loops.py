#While loop
#while loop:
#            Initilization           |   i = 1
#            Condtition              |   while(i<=10):
#                                        print(i)
#            increment / decrement       i+= 1
#

#Example
i = 10
while i<=50:
    print(i)
    i += 10

print("***")

#Example 2
i = 1
while i <=10:
    print(i * 7)
    i += 1

#Example While loop with condition
i= 1
while i <= 20:
    if i % 2 == 0:
        print(i)
    i += 1

#Example while loop with user input (real-life use)
password = ""
while password != "Admin123":
    password = input("Enter password: ")
print("Access Granted")




