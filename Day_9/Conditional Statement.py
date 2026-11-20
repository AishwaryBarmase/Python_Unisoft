#if cond:
#elif cond:
#else:

#WAP to print discount on the basis if following conditions
#20% on amount exceeding 10000.
#10% for amount between 5000-10000
#5% if it is between 1000 and 5000
# amount below 5000 no discount.
#Set amount to test all possible conditions.
#Case= 800, 2500, 7500, 15000

arr = [800, 2500, 7500, 15000]


def discounted(amount):
    discount = 0
    if amount <= 1000:
        print("No dicount for amount below", 5000)

    elif 1000 > amount <=5000:
        discount = amount * 0.05
        print("Discounted Price= ", amount - discount)

    elif 5000 > amount <=10000:
        discount = amount * 0.10
        print("Discounted Price= ", amount - discount)

    else:
        discount = amount * 0.20
        print("Discounted Price= ", amount - discount)

for ele in arr:
    discounted(ele)

