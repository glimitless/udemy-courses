"""
String Formatting
"""

first_name = 'Blue'
print('Hi ' +  first_name)
print(f'Hi {first_name}')

sentence = 'Hi {} {}'
last_name = 'Johnson'
print(sentence.format(first_name, last_name))