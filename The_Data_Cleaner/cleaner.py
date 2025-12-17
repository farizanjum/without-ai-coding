import json

with open("users.json", "r") as f:
    data=json.load(f)
    print(f"Data:{data}\n")

for users in data["users"]:
    print(f"Here Comes the Individual Dictionary: {users}")

valid_username=[]

for users in data["users"]:
    user_name=users["name"]
    if user_name!="" and not user_name.isdigit():
        valid_username.append(user_name)
    else:
        print(f"Here are all the Invalid Usernames: {user_name}\n")


print(f"Here are all the valid Usernames: {valid_username}")