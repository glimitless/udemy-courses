"""
String Assignment

Ask the user how many days until their birthday
and print an approx number of weeks until their birthday.

A week = 7 days
"""

while True:
    days = input('Enter the amount of days until your birthday: ')

    if days.isdecimal():
        if int(days) > 365:
            print('Input is to large of a number\n')
            continue
        else:
            weeks = round(int(days) / 7, 2)
            print(f'There are {weeks} weeks until your birthday.')
            break
    elif days.lower() == 'quit':
        print('Sorry you feel that way.')
        break
    else:
        print('Invalid input.\n')
