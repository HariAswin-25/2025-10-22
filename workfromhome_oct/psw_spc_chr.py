password=input("Enter a password:")
special_characters="!@#$%^&*"
if len(password)>=8 and any(char in special_characters for char in password):
    print("Password is strong")
else:
    print("Password is not strong")