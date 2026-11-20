# Store Inventory Management System

# Dictionary to store product details
inventory = {}


# 1. Function to add a new product
def add_product():

    product_id = input("Enter Product ID: ")

    # Check duplicate product ID
    if product_id in inventory:
        print("Product ID already exists!")
        return

    name = input("Enter Product Name: ")
    price = float(input("Enter Product Price: "))
    quantity = int(input("Enter Product Quantity: "))

    if price <= 0 or quantity < 0:
        print("Invalid price or quantity!")
        return

    inventory[product_id] = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    print("Product Added Successfully!")


# 2. Function to update product stock
def update_stock():

    product_id = input("Enter Product ID: ")

    if product_id in inventory:

        print("Current Stock:", inventory[product_id]["quantity"])

        new_quantity = int(input("Enter new quantity: "))

        if new_quantity >= 0:
            inventory[product_id]["quantity"] = new_quantity
            print("Stock Updated Successfully!")
        else:
            print("Invalid Quantity!")

    else:
        print("Product Not Found!")


# 3. Function to search product
def search_product():

    product_id = input("Enter Product ID: ")

    if product_id in inventory:

        product = inventory[product_id]

        print("\n----- PRODUCT DETAILS -----")
        print("Product ID:", product_id)
        print("Product Name:", product["name"])
        print("Price:", product["price"])
        print("Quantity:", product["quantity"])

    else:
        print("Product Not Found!")


# 4. Function to calculate total inventory value
def calculate_inventory_value():

    total_value = 0

    for product in inventory.values():

        total_value += product["price"] * product["quantity"]

    print("Total Inventory Value: Rs.", total_value)


# 5. Function to display low-stock products
def low_stock_products():

    print("\n----- LOW STOCK PRODUCTS -----")

    found = False

    for product_id, product in inventory.items():

        if product["quantity"] < 5:

            print("Product ID:", product_id)
            print("Product Name:", product["name"])
            print("Available Quantity:", product["quantity"])
            print("------------------------")

            found = True

    if not found:
        print("No Low Stock Products!")


# 6. Main Menu
def main():

    while True:

        print("\n===== STORE INVENTORY MANAGEMENT =====")

        print("1. Add New Product")
        print("2. Update Product Stock")
        print("3. Search Product")
        print("4. Calculate Inventory Value")
        print("5. Display Low Stock Products")
        print("6. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            update_stock()

        elif choice == "3":
            search_product()

        elif choice == "4":
            calculate_inventory_value()

        elif choice == "5":
            low_stock_products()

        elif choice == "6":
            print("Thank You for Using Inventory System!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


# Program execution
main()