def convert_to_integer(value):
    try:
        new_value = int(float(value))
        print(f"Covnerted into int and the value is: {new_value}")
    except ValueError:
        print('Invalid Input!')
    


value = input()
convert_to_integer(value)