"""
Dictionaries
"""

user_dictionary = {
    'username': 'blues_world',
    'name': 'blue',
    'age': 27
}
print(user_dictionary)
print(user_dictionary.get('username'), '\n')

user_dictionary['maritial_status'] = False
print(user_dictionary, f'Length: {len(user_dictionary)} attributes.\n')

user_dictionary2 = user_dictionary
user_dictionary3 = user_dictionary.copy()
user_dictionary.pop('age')
print(str(user_dictionary) + '\n' + str(user_dictionary2) + '\n' + str(user_dictionary3) + '\n')

for key in user_dictionary:
    print(key)
print()

for key, value in user_dictionary.items():
    print(key, value)
print()




user_dictionary.clear()
print(user_dictionary)

del user_dictionary