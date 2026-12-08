#this is not memory effecint as readlines store all lines in memory
#def count_lines(file):
#    return len(file.readlines())

#this is memory effecient as read line only read a line and move
def count_lines(file):
    return sum(1 for line in file)

with open('employee.txt', 'r') as file:
    print(count_lines(file))
    