import utlis

def withdraw():
    amount = float(input("Enter the amount you want to withdraw: "))
   
    if amount <= 0:
        print("Invalid amount!")
        return 0

    if amount > utlis.balance:
          print("Insufficient money in your account")
          return 0
    else: 
         utlis.balance -= amount
         utlis.transactions.append(f" Withdrew Rs {amount}")
         return amount