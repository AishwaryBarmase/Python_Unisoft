# If Else

#Check whether a person is adult

age = int(input("Enter your age: "))

if age>= 18:
    print("The person is an adult")
else:
    print("The person is not an adult")

## write a statement "Asus is a premium product of Rs. 50000."
#if product price is more than 50000 along with their prodcut name
#Take both input from the user.

product_name = input("Enter product name: ")
product_price = float(input("Enter product price: "))

if product_price >= 50000:
    print(product_name)
    print("Asus is a premium product of Rs.50000.")
else:
    print(product_name)
    print("This is not a premium product")