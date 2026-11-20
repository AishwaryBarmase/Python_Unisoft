#.intersection()

A = {1, 2, 3, 4, 5, 6}
B = {3, 4, 5, 6, 7, 8}

C = A & B
print(C)

c = A.intersection(B)
print(c)

#difference()

A = {1, 2, 3, 4, 5, 6}
B = {3, 4, 5, 6, 7, 8}

c = A - B
print(c)
d = B - A
print(d)

c = A.difference(B)
print(c)
d = B.difference(A)
print(d)

#symmetric_difference()

A = {1, 2, 3, 4, 5, 6}
B = {3, 4, 5, 6, 7, 8}

print(A ^ B)
print(B ^ A)
c = A.symmetric_difference(B)
print(c)

d = B.symmetric_difference(A)
print(d)


A = {1, 2, 3, 4, 5, 6, 7, 8, 9}
B = {3, 4, 5, 6, 7, 8}
C = {10, 11, 12, 13, 14}

print(B.issubset(A))  # Set B is said to be the subset of set A
               # if all elements of B are same

print(A.issuperset(B))  # Set A is said to be superset of Set B if
                 # all elements of B are present in A

print(C.isdisjoint(A))  #Two sets are said to be disjoint if they have no
                 #common elements


