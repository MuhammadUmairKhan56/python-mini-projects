
# mini_project_1:
def number_Guessing_Game():
    Hidden_num = 145
    while True:
        num = int(input("Enter you num:- "))
        if num == Hidden_num:
            print("You are great this is exactly")
            break
        elif num <= 100:
            print("This num is more less")
        elif num >= 150:
            print("This num is greaterthan Hidden number")
        elif num >100 and num <150:
            print("--:This is almost in range of Hidden num:--")
        else:
            print("you are out of the game")
number_Guessing_Game()

                

        


