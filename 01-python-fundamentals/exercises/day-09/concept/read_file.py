try:
    file = open("file.txt", "r")
    content = file.read()
    read_line = file.readline()
    read_lines = file.readlines()
    print("read whole content".center(50, "="))
    print(content)
    print("read single line".center(50, "="))
    print(read_line)
    print("read all line in one go".center(50, "="))
    print(read_lines)
    file.close()

#IMPORTANT NOTE: when we open any file and read it then in file program uses one cursor to read it 
# as program continues to read the file the cursor keep moving hence when read file 
# get executed the cursor reach out to the end of the file and when we tried above other read line 
# or somthing is not giving out put we are already at the end hence.

except FileNotFoundError:
    print("File does not exist.")
