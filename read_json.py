import json

with open("user.json") as f:
    user = json.load(f)

print(user)