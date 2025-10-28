from collections import deque
import random

#initialize an empty queue
q = deque()

#append elements
q.append("Kirevu")
q.append("Sharif")
q.append("Travor")
print(f"These are the people: {list(q)}")

#remove from the queue
removed = q.popleft()
print(f"\nI have removed: {removed}")
print(f"The remaining people are: {list(q)}")

#check if full or empty
if q == deque:
    print("\nThere are no individuals!")
else:
    print(f"\nThe list has: {list(q)}, it is not empty")

#peek
def peek(q):
    if q == deque:
        print("\nThere is nothing to peek")
    else:
        print(f"\nThe person to peek is {q[0]}")
peek(list(q))

#view
print(f"\nThe list viewed is {list(q)}")

