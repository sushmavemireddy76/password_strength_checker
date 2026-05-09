password= input("enter your password")
if len(password)<5:
    print("its a weak password")
elif len(password)>8:
    print("its medium password")
elif "@"in password or "#" in password or "$" in password:
    print("its a strong password")
else:
    print("its a good password")