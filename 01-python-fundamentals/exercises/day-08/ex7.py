try:
    num = int(input())
    result = 100/num
except ValueError:
    print('Invalid value error!')
except ZeroDivisionError:
    print('Can not divide by zero!')
else:
    print(f'Result is {result}')
finally:
    print('Program executed successfully!')