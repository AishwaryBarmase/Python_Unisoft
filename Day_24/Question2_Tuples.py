# wards = (
#     ("General", 50, 42),
#     ("ICU", 20, 18),
#     ("Pediatric", 30, 15),
#     ("Emergency", 25, 25),
#     ("Maternity", 20, 12)
# )
# Each record contains (ward_name, total_beds, occupied_beds).
#
# Tasks:
# - Calculate available beds in each ward.
# - Find the ward with the highest occupancy percentage.
# - Display wards with less than 20% bed availability.
# - Calculate total hospital occupancy and availability percentages.
# - Identify wards that have no available beds.

wards = (
    ("General", 50, 42),
    ("ICU", 20, 18),
    ("Pediatric", 30, 15),
    ("Emergency", 25, 25),
    ("Maternity", 20, 12)
)
high_occupency =[]
full_wards = []
less_available = []
all_total = 0
availabe = 0
all_available = 0
wards_list = []
for i in range(len(wards)):
    wards_list = list(wards[i])
    total_beds = wards_list[1]
    occupied_beds = wards_list[2]
    availabe = total_beds - occupied_beds
    all_available += availabe
    all_total += total_beds
    percent_occupency_beds = occupied_beds / total_beds * 100
    print(f"Available beds in {wards_list[0]} is: {availabe} ({percent_occupency_beds}%)")

    if percent_occupency_beds == 100:
        full_wards.append(wards_list[0])
    elif percent_occupency_beds >=90:
        high_occupency.append(wards_list[0])
    elif percent_occupency_beds > 80:
        less_available.append(wards_list[0])

hospital_beds_occupencey = (all_total - all_available) / all_total * 100
hospital_beds_availability = all_available / all_total * 100

print("Wards with high occupency: ", high_occupency)
print("Wards with less than 20% availability: ", less_available)
print("Hospital total available beds percentage: ", round(hospital_beds_availability, 2))
print("Hospital beds occupency percentage: ", round(hospital_beds_occupencey, 2))

