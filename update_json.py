import json

with open("user.json") as f:
    user = json.load(f)

user["learning"] = "Python"

with open("user.json", "w") as f:
    json.dump(user, f, indent=4)

print("Updated!")