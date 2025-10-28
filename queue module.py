from queue import Queue

q = Queue()
q.put(1)
q.put(2)
q.put(3)

print("Front element:", q.queue[0])
print("Removed:", q.get())
