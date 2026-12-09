#reading the json file
import json
with open('JsonFile.json', 'r') as file:
    print(json.load(file))