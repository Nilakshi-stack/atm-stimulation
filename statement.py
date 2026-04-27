import utlis

def show_statement():
    if not utlis.transactions:
        print("No transaction yet!!!")
    else:
        print("\nTRANSACTION HISTORY:")
        for t in utlis.transactions:
            print(t)