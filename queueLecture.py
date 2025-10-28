from collections import deque  #double ended queue, allows fast appending, removing

# create an empty queue
queue = deque()
print("Initial Queue:" , list(queue))

#add one character at a time from hello
word = "HELLO"
for ch in word:
    queue.append(ch)  #enqueue character
    print(f"After adding '{ch}':", list(queue))#enqueue the word Hello

