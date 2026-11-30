'''
Exercise 10 — Backend-style error handling
Create:
class UserNotFoundError(Exception):    pass

Then:
def get_user(user_id):

Use a dictionary such as:
users = {    1: "Manoj",    2: "Mohit",    3: "Ramesh"}

If the user doesn't exist, raise:
UserNotFoundError

Test both existing and non-existing users.
'''
class UserNotFoundError(Exception):
    pass

def get_user(user_id):
    users = {    1: "Manoj",    2: "Mohit",    3: "Ramesh"}
    if user_id not in users:
        raise UserNotFoundError('User does not exist')
    return users.get(user_id)


try:
    user_detail = get_user(int(input()))

except UserNotFoundError as error:
    print(f"Error: {error}")

else:
    print(user_detail)

finally:
    print("Result found successfully!")