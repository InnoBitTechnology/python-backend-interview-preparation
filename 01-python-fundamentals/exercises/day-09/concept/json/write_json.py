import json

employee = {
    "name": "Manoj",
    "role": "Python Backend Developer",
    "experience": 4
}

with open("employee.json", "w") as file:
    json.dump(employee, file)