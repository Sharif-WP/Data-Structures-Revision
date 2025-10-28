my_list  = []
mixed_list = [1, "hello world", 3.14, True]
fruits = ["banana", "apple", "orange"]
fruits.append("Matooke")
print("These are the fruits:", fruits)

fruits.extend(["grapes", "vinegar"])  #puts an element at the end of the list
print("These are extended: ",fruits)

fruits.insert(1, "blueberry")   #inserts an element at a given index
print("These are inserted fruits", fruits)

fruits.remove("banana")    #removes an element from the list
print("This is after removing: ", fruits)

#numpy
temp_list = [1,2,3]
temp_list.clear()
print("After clear: ", temp_list)

index = fruits.index("apple")  #indexing of an item
print(f"This is the index of: {fruits}", index) 


count = fruits.count("apple") #counting of an element in a list
print("Count of: ", count)

fruits.reverse() #reverses the order of the list
print("Reversed order: ", fruits)

fruits_copy = fruits.copy()
print("This is the copied list: ", fruits)

print("Length of fruits:", len(fruits))

#printing max and min of the elements
print("Max Number:", max([1,2,3,45,5]))
print("MIn number: " , min([1,2,3,45,5]))

#slicing of numbers
print("First 2 fruits: ", fruits[:2])
print("Last 2 fruits: ", fruits[-2:])
print("Every other fruits", fruits[::2])
