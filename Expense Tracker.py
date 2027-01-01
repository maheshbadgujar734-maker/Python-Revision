expenses=[]
def add_expense():
    amount=input("Enter The Amount of shopping").strip()
    if not amount.isdigit():
        print("invalid amount")
        return
    amount=int(amount)
    allowed_categories = ["food", "travel", "rent", "shopping", "utilities", "health", "other"]
    print("Categories:", ", ".join(allowed_categories))
    categories=input("Enter The Category:").strip().lower()
    if categories not in allowed_categories:
        print("Enter Valid Category")
        return
    note=input("Enter Note").strip().lower()
    if(len(note)>20):
        print("Note Should Be Shorter")
        return
    expense={
        "amount":amount,
        "category":categories,
        "note":note
    }
    expenses.append(expense)
    print("Expense Added Successully")
def view_expense():
    if not expenses:
        print("No Expenses Yet")
        return
    else:
        print(f"/nTranssaction")
        for i,exp in enumerate(expenses,start=1):
            print(f"\nTransaction {i}")
            print(f"Amount   : ₹{exp['amount']}")
            print(f"Category : {exp['category'].title()}")
            print(f"Note     : {exp['note']}")            
def total_expense():
    if not expenses:
        print("No expenses Is Added")
        return
    total=sum(exp["amount"]for exp in expenses)
    print("Total Sum:",total)
def filter_by_category():
    found=False
    allowed_categories = ["food", "travel", "rent", "shopping", "utilities", "health", "other"]
    print("Categories:", ", ".join(allowed_categories))
    categories_1=input("Enter The Category:").strip().lower()
    for exp in expenses:
        if exp["category"] ==categories_1:
            print(f"Transactions\n")
            print(f"Amount   : ₹{exp['amount']}")
            print(f"Category : {exp['category'].title()}")
            print(f"Note     : {exp['note']}") 
            found=True
    if found is False:
        print("There is no Transaction For This Category")
while True:
    print("**********************************************")
    print("              1.Add Expense                   ")
    print("              2.View Expense                  ")
    print("              3.Total of Expenses             ")
    print("              4.Filter Expenses By Category   ")
    print("              5.Exit                          ")
    print("**********************************************")
    choice=input("Enter The Choice")
    if not choice.isdigit():
        print("Enter A Valid Input")
        continue
    choice=int(choice)
    if choice==1:
        add_expense()
    elif choice==2:
        view_expense()
    elif choice==3:
        total_expense()
    elif choice==4:
        filter_by_category()
    elif choice==5:
        print("Exiting!!!")
        break
    else:
        print("Enter The Valid Number")