"""
For & While Loops
"""

# For loops
my_list = [1, 2, 3, 4, 5]
sum_of_my_list = 0
days_of_the_week = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']

for number in my_list:
    print(number)
    sum_of_my_list += number
print(f'sum: {sum_of_my_list}\n')

for x in range(len(my_list)):
    print(x)
print()

for x in range(3, 6):
    print(x)
print()

for day in days_of_the_week:
    print(f'Happy {day}')
print()

# While loops

total = 0
while total < 5:
    total += 1
    if total == 3:
        continue
    print(total)
    if total == 4:
        break
else:
    print('Total is now larger or equal to 5')