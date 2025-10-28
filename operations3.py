from collections import deque

# create a lunch line with a max size of 3
lunch_line = deque(maxlen=3)

# check if the line is empty
def is_empty(line):
    return len(line) == 0

# check if the line is full
def is_full(line):
    return len(line) == line.maxlen

# add student to the line (enqueue)
def enqueue(line, student):
    if is_full(line):
        print(f"\nCannot add {student}, line is full.")
    else:
        line.append(student)
        print(f"\nAdded {student} to the line. Line now: {list(line)}")

# remove a student from the line (dequeue)
def dequeue(line):
    if is_empty(line):
        print("\nThe line is empty, no one to remove.")
    else:
        removed = line.popleft()
        print(f"\n{removed} has been served and left the line. Line now: {list(line)}")

# peek at the first student
def peek(line):
    if is_empty(line):
        print("\nLine is empty. No one to peek.")
    else:
        print(f"The next student to be served is {line[0]}")

# review the whole queue
def view(line):q
    print(f"\nThe current line: {list(line)}")

# ------ Demonstration -----
enqueue(lunch_line, "Clara")
enqueue(lunch_line, "Sharif")
enqueue(lunch_line, "Kirevu")  # fills the space

peek(lunch_line)
dequeue(lunch_line)
peek(lunch_line)

enqueue(lunch_line, "Trevor")  # Now there is space
view(lunch_line)
