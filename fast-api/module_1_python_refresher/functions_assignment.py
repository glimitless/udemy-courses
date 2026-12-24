"""
Functions Assignment
"""

def make_user(first_name:str, last_name:str, age:int) -> dict:
    """
    Compile first name, last name, and age of user into a single dictionary
    """

    user_dict = {
        'first_name': first_name,
        'last_name': last_name,
        'age': age
    }

    return user_dict

user = make_user(first_name='Blue', last_name='Johnson', age=27)
print(user)