question = input("What do you want to search? ")

with open("files/notes.txt") as f:
    content = f.read()

if question.lower() in content.lower():
    print("Found!")
else:
    print("Not found!")                                                                                 