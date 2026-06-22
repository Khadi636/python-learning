import json

user = {
    "name": "Karin",
    "age": 34,
    "city": "London"
}

with open("new_user.json", "w") as f:
    json.dump(user, f, indent=4)

print("JSON file created!")