# project number ten:===
def virtual_bank_Account():
    currant_balance = 30000
    while True:
        print("1. For balancecheck")
        print("2.For Deposit")
        print("3.For Withdraw")
        print("4. For Exit")
        chiose = int(input("Enter your chiose:= "))
        match chiose:
            case 1:
                print("your currant balance in account is ",currant_balance)
            case 2:
                amount = int(input("Enter amount for deposit:= "))
                currant_balance += amount
                print("Successfully deposited! New balance is:=", currant_balance)
            case 3:

                Withdraw_balance = int(input("Enter amount to withdraw:= "))
                if currant_balance < Withdraw_balance:
                    print("Your balance is low")
                    continue
                else:
                    currant_balance -= Withdraw_balance
                    print("withdraw successfully! Remaining balance:", currant_balance)
                    

            case 4:
                    print("oky go to home your work done")
                    break
            case _:
                print("Inalid choice! Please try again.")
virtual_bank_Account()