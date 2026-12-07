def password_checker():
    securit_password =[16101778]
    while True:
        password = int(input("Enter Your password:-- "))
        if password == securit_password:
            print('yes! you are eligible to enter to private room')
            break
        else:
            print('NO! Its wrong! Try again')
            
print(password_checker())