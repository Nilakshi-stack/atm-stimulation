import utlis
from show_balance import show_balance
from deposit import deposit
from withdraw import withdraw
from statement import show_statement

def atm():
    while True:
        print("------ATM Stimulation------")
        print("\n1. Show balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Statement")
        print("5. Exit")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            show_balance()
        elif choice == 2:
              deposit()
        elif choice == 3:
              withdraw()
        elif choice == 4:
            show_statement()
        elif choice == 5:    
            print("THANK YOU !!! You are exiting our system")
        else:
            print("invalid choice")

atm()