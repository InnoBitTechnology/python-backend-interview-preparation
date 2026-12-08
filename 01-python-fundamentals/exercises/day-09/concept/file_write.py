file = open("file3.txt", "w")
file.write("Hello Python - This content has over written the previous content")


file.close()

file = open("file3.txt", "a")
file.write("\nNew content at the end added using append function!")

file.close()

file = open("file3.txt", 'r')
for line in file:
    print(line)

file.close()