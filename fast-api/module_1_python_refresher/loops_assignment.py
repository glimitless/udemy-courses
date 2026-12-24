"""
LESSS GOOOOOO
"""

days_of_the_week = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']

i = 1
while i <= 3:
    print(f'Iteration #{i}')
    for day in days_of_the_week:
        if day == 'Monday':
            continue
        print(day)
    i += 1
    print()
else:
    print('Days successfully printed 3 times each.')
