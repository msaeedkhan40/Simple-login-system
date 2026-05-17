# Simple login System

correct_username = "saeed"
correct_password = "12345"

attempt = 3

while attempt > 0:
    username = input("enter your username : ")
    password = input("enter your password : ")

    if correct_username == username and correct_password == password:
        print("login successfully...")
        break
    else:
        attempt -= 1
        print("Wrong username or password")
        print("Remaining attempt : ",attempt)

if attempt == 0:
  print("account block. because of many attempts")