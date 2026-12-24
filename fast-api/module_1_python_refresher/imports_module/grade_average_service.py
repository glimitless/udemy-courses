"""
Function for calculate homework grade average
"""

def calculate_homework_avr(homework_assignments_arg:dict) -> float:
    sum_of_grades = 0
    for grade in homework_assignments_arg.values():
        sum_of_grades += grade
    return sum_of_grades / len(homework_assignments_arg)