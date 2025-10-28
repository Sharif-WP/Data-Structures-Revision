from collections import deque

#initialize an empty queue
queue = deque()

#enqueue 5
queue.append(5)
print("Enqueue (5) -> queue:",list(queue))

#enqueue 10
queue.append(10)
print("Enqueue (10) -> queue:",list(queue))

#enqueue 15
queue.append(15)
print("Enqueue (15) -> queue:",list(queue))

#dequeue  removes the first element
removed = queue.popleft()
print(f"Dequeue() ->Removes {removed} ->Queue:",list(queue))

