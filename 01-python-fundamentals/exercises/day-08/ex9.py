'''
Exercise 9 — __name__
Create a Python file containing:
def greet(name):    return f"Hello {name}"


Then add:
if __name__ == "__main__":    print(greet("Manoj"))


Explain what happens when:
python file.py

is executed versus when the file is imported.
'''
from ex9a import greet

print(greet('ramesh'))

