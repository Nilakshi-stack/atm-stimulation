import utlis
def deposit():
    amount = float(input("Enter an amount to be deposited: "))
    
    if amount <= 0:
       print("Sorry!! please enter a valid amount")
       return 0
    else:
        utlis.balance += amount
        utlis.transactions.append(f"deposited Rs{amount}")
        return amount
        