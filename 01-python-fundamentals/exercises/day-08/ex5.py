class LoginErrorException(Exception):
    pass

def login(username, password):
    if len(username) == 0:
        raise LoginErrorException('Username must not be empty!')
    if len(password) == 0:
        raise LoginErrorException('Password must not be empty!')
    if len(password) < 8:
        raise LoginErrorException('Password must contain atleast 8 characters!')
    return print('Username and password accepted.')

try:
    login(username=input(), password=input())

except LoginErrorException as error:
    print(error)

