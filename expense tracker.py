print("==== EXPENSE TRACKER ====")
expenses = []

while True:
    print("1.Add expenses")
    print("2.view expenses")
    print("3.Highest expenses")
    print("4.lowest expenses")
    print("5.Search")
    print("6.Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        amount = int(input("Enter the amount: "))
        category = input("Enter the cateagory: ")
        expenses.append({
            "amount":   ,
            "category"  :
        })
    elif choice == "2":
      if len(expenses) == 0:
        print("No expenses found!")
      else:
        for expense in expenses:
            print("Amount:", expense["amount"])
            print("Category:", expense["category"])
            