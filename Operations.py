from collections import deque

#Initialize a queue with a fixed size (for is_full check)
queue = deque(maxlen=5)

#Check if queue is empty
def is_empty(q):
    return len(q) == 0

#Check if queue is full
def is_full(q):
    return len(q) == q.maxlen

#Peek (view front without removing)
def peek(q):
    return q[0] if not is_empty(q) else None

#View queue
def view_queue(q):
    return list(q)

#Enqueue operation
def enqueue(q, value):
    if is_full(q):
        print(f"Cannot enqueue({value}) -> Queue is full:", view_queue(q))
    else:
        q.append(value)
        print(f"Enqueue {queue}")
enqueue(queue, 30)
enqueue(queue, 35)  # This should show "Queue is full"

def view_queue(q):
    return list(q)

#Enqueue operation
def enqueue(q, value):
    if is_full(q):
        print(f"Cannot enqueue({value}) -> Queue is full:", view_queue(q))
    else:
        q.append(value)
        print(f"Enqueue({value}) -> Queue:", view_queue(q))

#Dequeue operation
def dequeue(q):
    if is_empty(q):
        print("Cannot dequeue -> Queue is empty")
    else:
        removed = q.popleft()
        print(f"Dequeue() -> Removes {removed} -> Queue:", view_queue(q))

#Test operations
enqueue(queue, 5)
enqueue(queue, 10)
enqueue(queue, 15)

print("Peek -> Front element:", peek(queue))
print("Is Empty? ->", is_empty(queue))
print("Is Full? ->", is_full(queue))

dequeue(queue)
enqueue(queue, 20)
enqueue(queue, 25)
enqueue(queue, 30)
enqueue(queue, 35)  # This should show "Queue is full"
