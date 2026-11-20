# A ride-booking app calculates fares as follows:
#
# Base fare: ₹50.
#
# Distance charge: ₹12 per km.
#
# If demand is high, add 25% of the base fare plus distance charge.
#
# If the ride is at night, add ₹30.
#
# If the passenger has premium membership, apply a 10% discount after all surcharges.
#
# Task: Calculate the final fare using conditional statements only.

distance = float(input("Enter distance in kilometers: "))
fare = 50
high_demand = True
Day_or_Night = "Night"
is_member = True

if high_demand:
    fare += fare * 0.25

if Day_or_Night == "Night":
    fare += 30

fare += distance * 12

if is_member:
    fare -= fare * 0.10

print("Final fare fees: ", fare)

