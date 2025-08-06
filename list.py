# empty list
my_list = []

# append elements
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)

# Insert 15 at position 2
my_list.insert(1, 15)
print(my_list)

# extend my_list with another list
another_list = [50, 60, 70]
my_list.extend(another_list)
print(my_list)

# remove last element in the list
my_list.pop()
print(my_list)

# sort in ascending order
my_list.sort()
print(my_list)

# find and print index of 30
index_30 = my_list.index(30)
print("Index of 30 is:", index_30 )