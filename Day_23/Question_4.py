#A Queue system needs to move the first element to the end of the list.

que = [10, 20, 30, 40, 50]
print(que)
que[0], que[-1] = que[-1], que[0]
print(que)
