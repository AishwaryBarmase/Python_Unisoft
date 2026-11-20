#Kanisha went to a shopping mall for shopping for her brother's birthday
#plan. When she entered she noticed discount sales in there.
#item more than 50K -> 5% discount otherwise-> 2% discount

item_price = float(input("Enter the price of item: "))

if item_price>50000:
    discount= item_price * 0.05
    print("original price= ", item_price, "Discount= ", discount, "Discounted Price= ", item_price-discount)
else:
    discount= item_price * 0.02
    print("original price= ", item_price, "Discount= ", discount, "Discounted Price= ", item_price-discount)