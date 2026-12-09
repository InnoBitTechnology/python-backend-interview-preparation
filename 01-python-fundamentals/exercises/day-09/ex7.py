import json

employee = {
    "name": "Manoj",
    "role": "Python Backend Developer",
    "experience": 4,
    "skills": ["Python", "Django", "PostgreSQL"]
}

with open('Employee.json', 'w') as file:
    json.dump(employee, file)


with open('Employee.json', 'r') as file:
    print(json.load(file))