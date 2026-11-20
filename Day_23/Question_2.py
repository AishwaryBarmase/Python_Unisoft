#A registration system stores repeated students IDs.
# Create a new list containing only
#unique IDs while preserving their original order.

ids = [101, 102, 101, 103, 102, 104]
unique_ids = []

for i in ids:
    if i not in unique_ids:
        unique_ids.append(i)


print(unique_ids)
