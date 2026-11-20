#Take product price, quantity and membership type.
#Calculate.
#Total = price x quantity
#Dsicount:
# Total >= Rs.10000 -> 20%
# Total >= Rs. 5000 -> 10%
# Total >= Rs. 2000 -> 5%
#Otherwise no discount
#Premium members get an additional 5% discount

try:
    product_price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))
    membership_type = input("Enter membership type (Standard or Premium): ").capitalize()

    total = product_price * quantity

    if total >= 10000:
        discount = total * 0.20
    elif total >= 5000:
        discount = total * 0.10
    elif total >=2000:
        discount = total * 0.05
    else:
        print("No dsicount on total less than 2000")

    total -= discount

    if membership_type == "Premium":
        discount = total * 0.05
        total -= discount
    else:
        print("No discount for Standard Members")

    print("Your total discount= ", discount, "Your final bill is= ", total)

except:
    print("Enter details")

