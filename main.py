from service import login,register,logout


while True:
    choice = input('choice : ')
    if choice == '1':
        username = input('username : ')
        password = input('password : ')
        
        result = login(username,password)
        
        print(result)

    elif choice =="2":
        username = input("Username kirit: ")
        email = input("email kirit: ")
        password = input("password kirit: ")

        result = register(username,password,email)

        print(result)

    elif choice == "3":
        result = logout()
        print(result)
            
    
    elif choice == 'q':
        break



    else:
        print("Xato raqam kiritding!!!!!!!!!!!!!!!!!!!!!!")

            
    