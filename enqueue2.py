from collections import deque

#initialize an empty queue
queue = deque()

#enqueue 5
queue.append(5)
print("\n\n Enqueue (5) -> queue:",list(queue))

#enqueue 10
queue.append(10)
print("\n\n Enqueue (10) -> queue:",list(queue))
#enqueue 15
queue.append(15)
print("\n\n Enqueue (15) -> queue:",list(queue))
#dequeue  removes the first element
removed = queue.popleft()
print(f"\n\n Dequeue() ->Removes {removed} ->Queue:",list(queue))


#full or empty
if queue == deque():
    print("\n\n The queue is empty")
else:

    print(f"\n\nThe queue has elements {list(queue)}")

#peek
def peek(queue):
    if list == 'queue':
        print("\nList is empty. No one to peek.")
    else:
        print(f"\n\n The next student to be served is {queue[0]}, this is peeking!")
peek(list(queue))

#view
def view(queue):
        print(f"\n\n The current line to view is {list(queue)} ")
view(queue)
