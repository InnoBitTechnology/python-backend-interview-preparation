'''number = int(input("Enter number: "))
print(100 / number)

#above throughs the zerodivisionerror
'''

'''#try except

try:
    number = int(input("Enter a num: "))
    result = 100/number
    print(result)
except ZeroDivisionError:
    print("Can not divide by Zero!")
'''

'''#try catch except
try:
    number = int(input("Enter number: "))
    result = 100 / number

except ValueError:
    print("Please enter a valid number.")

except ZeroDivisionError:
    print("Number cannot be zero.")
'''

'''#multiple exception
try:
    number = int(input("Enter number: "))
    result = 100 / number

except (ValueError, ZeroDivisionError):
    print("Invalid input.")

#NOTE: However, if you need different responses, use separate blocks: try catch except methode "above mentioned"
'''

'''#else: The else block runs only when the try block completes successfully without an exception.
try:
    number = int(input("Enter number: "))

except ValueError:
    print("Invalid number.")

else:
    print(f"You entered {number}")
'''

'''#FINALLY: finally runs regardless of whether an exception occurred.
try:
    number = int(input("Enter number: "))
    print(100 / number)

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Execution completed.")
'''

#COMPLETE STRUCTURE
try:
    number = int(input("Enter a number: "))
    result = 100 / number

except ValueError:
    print("Invalid number.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print(f"Result: {result}")

finally:
    print("Operation completed.")