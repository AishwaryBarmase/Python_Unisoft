# #An online store applies these delivery rules:
#
# #Order value ≥ ₹1,000: Free delivery.
#
# #Order value below ₹1,000 and distance ≤ 5 km: ₹40 delivery fee.
#
# #Distance above 5 km and ≤ 15 km: ₹80 delivery fee.
#
# #Distance above 15 km: ₹150 delivery fee.
#
# #Express delivery adds another ₹50 unless delivery is free.
#
# #Task: Calculate the final delivery fee using conditional statements.

# def is_express(fee, boolean):
#     if boolean:
#         return fee + 50
#     else:
#         return fee
#
# def ordervalue(amt, distance, Express_delivery):
#     if amt >= 1000:
#         return 0
#     elif distance <= 5:
#         fees = is_express(40, Express_delivery)
#         return fees
#     elif distance <= 15:
#         fees = is_express(80, Express_delivery)
#         return fees
#     else:
#         fees = is_express(150, Express_delivery)
#         return fees
#
# value = int(input("Enter order value: "))
# dist = int(input("Enter distance: "))
# Express_delivery = input("is express delivery True or False: ")
# fees = ordervalue(value, dist, Express_delivery)
# print("Free Delivery" if fees < 0 else "Your delivery charges are: ",fees)


value = int(input("Enter order value: "))
delivery_fee = 0
express_delivery = False
if value >= 1000:
    print("Free Delivery")
else:
    dist = float(input("Enter order distance: "))
    express_delivery = bool(input("is express delivery: "))
    if dist <= 5:
        delivery_fee += 40
    elif dist <= 15:
        delivery_fee += 80
    elif dist > 15:
        delivery_fee += 150

if delivery_fee:
    if not express_delivery == False:
        delivery_fee +=50
        print("Delivery fee: ",delivery_fee)
    else:
        print("Delivery fee: ",delivery_fee)





