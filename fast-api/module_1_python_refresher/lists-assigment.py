"""
Lists assignment
"""

zoo = ['Girafe', 'Kangaroo', 'Lion', 'Monkey', 'Zebra']

zoo.pop(3)
zoo.append('Chimpanzee')
zoo.pop(0)

print(zoo)
print(zoo[:3])

for animal in zoo:
    print(animal)