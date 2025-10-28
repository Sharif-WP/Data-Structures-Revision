from collections import deque





#clear -->clear the queue
queue= deque()  #initializing an empty queue

#enqueue --> add an item
queue.append('Sharif')
queue.append('Kirevu')
queue.append('Sulait')

print(queue)

#dequeue  -->remove from the front
if len(queue)>0 :
    removed= queue.popleft()
    print(f"\n\nThe first element is removed: {removed}")
    print("After the dequeue",list(queue))
else:
    print("\nThe element is not removed yet")
        
#peek  -->check the first item
if len(queue) >0:
    print("\nThe first element is: ", queue[0])
else:
    print("\nThere is no element to peek")

#view -->view the queue
print("\nThis is the viewed queue", list(queue))

#check if empty
if len(queue) == 0:
    print("\nThe list is empty")
else:
    print("The list not empty")

#Adding more items
queue.append("Travor")
queue.append("Goretti")
print(f"These  are the appended values: {queue}")

#find size of the queue
print("Queue size: ", len(queue))

#check if the line is full
#if queue.equals len(queue):
    #print("The queue is full")
#else:
    #print("The queue is not full")
