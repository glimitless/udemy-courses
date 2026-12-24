"""
Functions
"""

def my_function():
    print('inside my function')

def print_my_name(first_name:str, last_name:str) -> None:
    '''
    Prints the passed first and last names in a hello message
    '''
    print('Hello', first_name + ' ' + last_name)

def print_numbers(highest_number:int, lowest_number:int):
    print(highest_number)
    print(lowest_number)

def print_list(l:list) -> None:
    for item in l:
        print(item)

def multiply_numbers(a:int=0, *rest:int) -> int:
    product = a
    for number in rest:
        product *= number
    return product

print('hello and welocome to functions')
my_function()
print()

print_my_name('Blue', 'Johnson')
print_numbers(lowest_number=4, highest_number=20)
print()

multiplicand = 3
multiplier = 4
print(f'{multiplicand} x {multiplier} = {multiply_numbers(multiplicand, multiplier)}')
print()

number_list = [1, 2, 3, 4, 5]
print_list(number_list)