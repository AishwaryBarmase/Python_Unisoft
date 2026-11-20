# Calculate water bill based on consumption:
# 0 - 100 litres -> Rs.2/litre
# 101 - 200 -> Rs.3/ litre
# 201 - 500 -> Rs.5/litre
# above 500 -> Rs.8/litres
#if consumption exceeds 500 litres, display "High water Consumption

water_consumption = int(input("Enter the units for water consumption: "))

if water_consumption <= 100:
    usage = water_consumption * 2
elif water_consumption <= 200:
    usage = water_consumption * 3
elif water_consumption <= 500:
    usage = water_consumption * 5
elif water_consumption < 500:
    usage = water_consumption * 5
    print("High Water Consumption")
else:
    print("Enter valid water consumption")
print("Your Bill is: ", usage)