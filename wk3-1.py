# Username Length Check;
username = input("Enter a username: ")

if len(username) < 5:
    print("Username too short")
else:
    print("Username accepted")