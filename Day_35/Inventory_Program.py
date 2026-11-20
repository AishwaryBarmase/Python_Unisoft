# Create a program using separate functions to manage store inventory.
# Requirements:
# Add new products with product ID, name, price and quantity.
# Update existing product stock.
# Search products using product ID.
# Calculate total inventory value.
# Display products with stock below 5.
# Prevent duplicate product IDs.

products = {1 : ["Apples", 120.0, 65], 2: ['Oranges', 30.0, 400]}

def view_inventory():
    print(products)

def Add_inventory():
    id = int(input("Enter Product ID: "))
    name = input("Enter Product Name: ")
    price = float(input("Enter Product Price: "))
    quantity = int(input("Enter Product Quantity: "))

    products.update({id : [name, price, quantity]})
    print(products)

def Update_inventory(*product):
    stock_id = int(input("Enter Product ID: "))
    print(products.get(stock_id))
    user_input = int(input("1)Update Name,  2) Update price, 3) Update quantity, 4) Remove product: "))
    if user_input == 1:
        products[stock_id][0] = input("Enter Product Name: ")
    elif user_input == 2:
        products[stock_id][1] = input("Enter Product Price: ")
    elif user_input == 3:
        products[stock_id][2] = int(input("Enter Product Quantity to update: "))
    elif user_input == 4:
        products.pop(stock_id)
    print(products)

def Stock_inventory(*product):
        stock_id = int(input("Enter Product ID: "))
        print("#",stock_id, products.get(stock_id, "Product not found"))
        print("\n")


def Value_inventory(*product):
    total_price = 0
    total_quantity = 0
    for stock_id in products:
        total_price += products.get(stock_id)[1]
    for stock_id in products:
        total_quantity += products.get(stock_id)[2]
    print("Total Inventory Value: ", total_price * total_quantity )

def Lowstock_inventory(*product):
    for stock_id in product:
        if products.get(stock_id)[2] <= 5:
            print(f"Item: {stock_id} Product stock: {products.get(stock_id)[2]}")

while True:
    print("Welcome to Unisoft Mart")
    print("Logged in as Store Manager")
    print("What would you like to do?")
    print("1. View Inventory")
    print("2. Add Inventory")
    print("3. Update Inventory")
    print("4. Stock Info")
    print("5. Inventory Value")
    print("6. View Low Stock Items")
    print("7. Exit")

    user_input = int(input("Select an Option: "))
    if user_input == 1:
        view_inventory()
    elif user_input == 2:
        Add_inventory()
    elif user_input == 3:
        Update_inventory()
    elif user_input == 4:
        Stock_inventory()
    elif user_input == 5:
        Value_inventory()
    elif user_input == 6:
        Lowstock_inventory()
    elif user_input == 7:
        break
    else:
        print("Enter valid choice (1 to 6)")
