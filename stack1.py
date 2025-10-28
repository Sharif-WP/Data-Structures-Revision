stack = []
stack.append(10)
stack.append(20)
stack.append(30)
stack.append(50)
print(stack)

#pop
top = stack.pop()
print("Popped: ", top)
print(top)
print("Peek element: ", stack[-1])

#check if empty or full, prevents stack underflow
print("IS empty: ", len(stack) == 0)


class Stack:
    def __init__(self):
        self.items = []

    def push(self,items):
        self.items.append(item)

    def pop(self):
        """this will return an item at last
        return none
       """
        if not in self.isEmpty():
            return self.items.pop(self)
        return none

    def peek(items):
            if not in self.isEmpty():
                return self.items[-1]
            return None

    def isEmpty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)
