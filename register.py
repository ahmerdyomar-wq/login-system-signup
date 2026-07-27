import json
import os
import getpass
#file to store user
USER_FILE= "users.json"
#load existing user from file
def load_users():
    if os.path.exists(USER_FILE):
     with open (USER_FILE,"r") as file:
        return json.load(file)
    else:
        
        return{"Ahmerdy":"12345","bello":"09876"}
def save_uses(users):
    with open (USER_FILE,"w") as file:
     json.dump(users,file)
       
users =load_users()

while True:
    print("==Login_System==")
    print("1.Login")
    print("2.Sign_up")
    print("3.Exit")
    choice = input("Choose option:")
    if choice =="1":
        username=input("Enter Username:")
        password=getpass.getpass(prompt="Enter Password:",mask="*")
        if username in users and users[username]==password:
            print("Login successful")
        else:
            print("Wrong login credentials")
    elif choice =="2":
        new_user = input("Enter new username:")
        if new_user in users:
            print("Username already exists")
        else:
            new_pass =input("Enter new password:")
            users[new_pass]=new_pass
            print("Registration successful!")
    elif choice=="3":
        print("Goodbye")
        break
    else:
        print("Invalid options!")
