Customer_Status = input("Is Customer Premium? (Yes / No): ")
Coupon = input("Enter Your Coupon: ")

print("Customer get Free Delivery: ")
print(Customer_Status == "Yes" or Coupon == "Free Delivery")