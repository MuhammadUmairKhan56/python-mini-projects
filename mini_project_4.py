def show_menue():
    ''' this function to show menue'''
    while True:
        print("1. Biryani")
        print("2. Chicken Tikka ")
        print("3. Fried Rice")
        print("4. Burger ")
        print("5. pizza ")
        your_beautiful_oftion: int(input("Enter your prety dish: "))
        match case :
            case 1:
                print("wow Biryani is Good option")
            case 2:
                print("wow Chicken Tikka is so Good option")
            case 3:
                print("Good Fried Rice is best for healt:::")
            case 4:
                print("you are burger boy ")
            case 5:
                Pizza_chiose =("1.large pizza or 2.small?  (option1 / option 2)")
                if Pizza_chiose == ' 1':
                    print("oky large pizza is best chiose")
                else:
                    print("oky small be is best chiose")
            case __:
                print("please select best option")
        name = input("Enter your name:= ")  
        age = input("Enter your age:= ")
        print(f"YOur name is{name}and your age is{age}")
        my_num = []
        for i in range(3):
            user_num = int(input(f"Enter number{i+1}:=="))
            if user_num < 0:
                print("only select positive number ")
                continue
            my_num.append(user_num)
        print("your beautiful list is:",my_num)
        break

show_menue()