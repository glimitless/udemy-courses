"""
Booleans and Operators
"""

like_coffee = True
like_tea = False
if like_coffee and like_tea:
    print('The drink tastes like a mixture of coffee and tea.')
elif like_coffee:
    print('The drink tastes like coffee.')
elif like_tea:
    print('The drink tastes like tea.')
print()

# Comparison operators
print('1 == 2 ->', 1 == 2)
print('1 != 2 ->', 1 != 2)
print('1 > 2 ->', 1 > 2)
print('1 >= 2 ->', 1 >= 2)
print('1 < 2 ->', 1 < 2)
print('1 <= 2 ->', 1 <= 2)
print()

# Logical operators
print('1 > 3 and 5 < 7 ->', 1 > 3 and 5 < 7)
print('1 > 3 or 5 < 7 ->', 1 > 3 or 5 < 7)
print('not 1 == 1 ->', not 1 == 1)
