#A person can get library membership if they have valid ID or they have proof of residence

ID_Proof = input("What is your id proof ( Addhar / PAN / Ration Card): ")
Residence_Proof = input("What is your residence proof ( Yes / No): ")

print(ID_Proof == "Addhar" or ID_Proof == "PAN" or ID_Proof == "Ration Card" or Residence_Proof == "Yes")
