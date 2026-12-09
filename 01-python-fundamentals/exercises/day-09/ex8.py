import json

def load_json(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data

    except FileNotFoundError:
        print("Error: File not found.")
        return None

    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")
        return None

result = load_json("Employee.json")
print(result)