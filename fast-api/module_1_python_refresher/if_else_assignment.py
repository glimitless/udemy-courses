from random import randint

num_grade = randint(0, 100)
letter_grade = ''

if num_grade >= 90:
    letter_grade = 'A'
elif num_grade >= 80 and num_grade <= 89:
    letter_grade = 'B'
elif num_grade >= 70 and num_grade <= 79:
    letter_grade = 'C'
elif num_grade >= 60 and num_grade <= 69:
    letter_grade = 'D'
else:
    letter_grade = 'F'

print(f'Student: \'Blue Johnson\'\nNumerical Grade: {num_grade}\nLetter Grade: {letter_grade}')