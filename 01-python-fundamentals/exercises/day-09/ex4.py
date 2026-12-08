def count_word(file):
    return len(file.read())


with open('employee.txt', 'r') as file:
    print(count_word(file))