def divide_numbers(a, b):
    try:
        return a/b
    except ZeroDivisionError:
        print('Can not divide by Zero!')

a = int(input("Value 1: "))
b = int(input("Value 2: "))
divide_numbers(a,b)