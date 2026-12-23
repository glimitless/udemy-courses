"""
Sets (unordered collections of unique values)
Cannot be indexed

Tuples (unchangeable ordered collections of values)
Duplicates allowed
Can be indexed
"""

# Sets
my_set = {1, 2, 3, 4, 5, 1, 2}
print(my_set)
print('Length: ' + str(len(my_set)))

for num in my_set:
    print(num)
else: 
    print()

my_set.discard(3)
print(my_set)

my_set.clear()
print(my_set)

my_set.add(6)
print(my_set)

my_set.update([1, 2, 3, 4, 5, 1, 2, 6])
print(my_set, '\n')

# Tuples
my_tuple = (1, 2, 3, 4, 5, 6)
print(my_tuple)
print('Index position 3:', my_tuple[3])