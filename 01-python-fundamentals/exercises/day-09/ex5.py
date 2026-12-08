def contains_word(filename, word):
    for wrd in filename:
        if word in wrd.split():
            return True
    return False
    


with open('employee.txt', 'r') as filename:
    print(contains_word(filename, word = input()))