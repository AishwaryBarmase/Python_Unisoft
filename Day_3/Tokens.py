#1) Keywords in Python

import keyword as k

print(k.kwlist)
print(len(k.kwlist))

#2) Identifiers

# 1Var = 15  Wrong
# print(1Var)  Wrong

Var1 = 15
print("\n", Var1) # Right

# Var-2 = 43  #Wrong
# print("\n", Var-2)

Var_2 = 45
print("\n", Var_2)

# True = 54  # Wrong
# print("\n", True)

_True = 54
print("\n", _True)