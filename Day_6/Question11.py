#A person can enter competation if they are registred and they are not disqualified
# and they have paid the entry fee.

Registred = True
Disqualified = False
EntryFeePaid = True

print((Registred and (not Disqualified) and EntryFeePaid) and "Person can Enter the Competation" or "Person cannot Enter the Competation")
print("\n")
Registred = True
Disqualified = False
EntryFeePaid = False

print((Registred and (not Disqualified) and EntryFeePaid) and "Person can Enter the Competation" or "Person cannot Enter the Competation")