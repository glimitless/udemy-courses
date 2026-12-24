"""
Dictionaries Assignment
"""

my_vehicle = {
    'model': 'Ford',
    'make': 'Explorer',
    'year': 2018,
    'mileage': 40000
}

my_vehicle2 = my_vehicle.copy()
my_vehicle2['number_of_tires'] = 4
my_vehicle2.pop('mileage')

for key, value in my_vehicle.items():
    print(f'key: {key}, value: {value}')
print()

for value in my_vehicle2.values():
    print(f'value: {value}')