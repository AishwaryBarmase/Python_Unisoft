#Membership Operator

names = ["Ram", "Shyam", "Laxman"]

print("Ram" in names)         #True
print("Venkat" not in names)  #True
print("Venkat" in names)      #False
print("Ram" not in names)     #False

print("\n")
#Identity Operator

a = [1, 2, 3]
b = a    #both point to same object
c = [1, 2, 3]

print(a is b)  # True (same memomry location)
print(a is c)  #False (different memory location)
print(a is not c)  #True (different memory location)


