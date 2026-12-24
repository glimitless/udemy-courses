"""
Imports
"""

from grade_average_service import calculate_homework_avr as calculate_avr

homework_assignment_grades = {
    'project_1': 85,
    'project_2': 100,
    'project_3': 81
}

print(round(calculate_avr(homework_assignment_grades), 2))