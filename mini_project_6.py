def start_game():
    Gases_num = 27
    chance = 0

    while chance <5:
        chance = chance+1
        num = int(input("Enter gases number:="))
        if num<1 or num>50:
            print("Please enter a number between 1 and 50")
            continue
        elif num>Gases_num:
            print("you number is biggerthan gases number")
        elif num<Gases_num:
            print("Your number is lesserthan gases number")
        elif num ==Gases_num:
            print('You are winner! congralution')
            break
start_game()