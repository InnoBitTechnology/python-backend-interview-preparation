

try:
    a = int(input())
    b = int(input())
    print(a/b)
except ValueError:
    print('Values are not correct!')
except ZeroDivisionError:
    print('can not divide by zero!')