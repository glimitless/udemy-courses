"""
Lists
"""

my_list = [80, 96, 72, 100, 8]
print(my_list, my_list[2])

my_list.append(79)
my_list.insert(2, 1000)
print(my_list[2:4], my_list[2:], my_list[:4])
print(my_list)

my_list.remove(96)
my_list.pop()
print(my_list)

my_list.sort()
print(my_list)
print()

people_list = ['blue', 'Gian-I']
print(people_list)

people_list[1] = 'blue_2'
print(people_list)
