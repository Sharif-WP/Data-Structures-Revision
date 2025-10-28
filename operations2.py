from collections import deque

# Create a lunch line with a max size of 3
lunch_line = deque(maxlen=3)

# Check if the line is empty
def is_empty(line):
    return len(line) == 0

# Check if the line is full
def is_full(line):
    return len(line) == line.maxlen

# Add student to the line (enqueue)
def enqueue(line, student):
    if is_full(line):
        print(f"\n Cannot add {student}. The line is full!")    
    else:
        line.append(student)
        print(f"\n {student} joined the line. Line now: {list(line)}")

# Remove student from the line (dequeue)
def dequeue(line):
    if is_empty(line):
        print("\n Cannot remove anyone. The line is empty!")
    else:
        removed = line.popleft()
        print(f"\n {removed} has been served and left the line. Line now: {list(line)}")

# Peek at the first student (front of the queue)
def peek(line):
    if is_empty(line):
        print("\n The line is empty. No one to peek at.")
    else:
        print(f"\n The next student to be served is: {line[0]}")

# View the whole queue
def view(line):
    print(f"\n Current line: {list(line)}")

# --- Demonstration ---
enqueue(lunch_line, " Ben")
enqueue(lunch_line, "Clara")
enqueue(lunch_line, " Alice")   # Fills the queue

peek(lunch_line)
dequeue(lunch_line)
peek(lunch_line)

enqueue(lunch_line, "David")   # Now there's space
view(lunch_line)

