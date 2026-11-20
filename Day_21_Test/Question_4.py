# A refund request is evaluated using these rules:
#
# If the order was never delivered, approve a full refund.
#
# If the product is damaged and reported within 7 days, approve a full refund.
#
# If the product is opened but not damaged, offer a 50% refund only if reported within 3 days.
#
# If the return window has expired, reject the request.
#
# Premium customers receive an additional 10% refund on eligible partial refunds, capped at the original purchase price.
#
# Task: Determine the refund amount and decision. Establish a clear priority for conflicting conditions.

is_delivered = True
product_price = int(input("Enter product price: "))

if not is_delivered:
    print("Full refund")
else:
    days = int(input("How many days? "))
    is_damaged = True
    is_open = True
    is_premium = True
    refund = 0
    if days > 7:
        print("Return windows closed")
    elif is_damaged and days <=7:
        print("Full refund")
    elif is_open and not is_damaged and days <=3:
        if is_premium:
            new_refund = (refund  + (product_price * 0.10))
            print(("Your refund amount is ", new_refund) if new_refund > product_price else "50% refund" )


