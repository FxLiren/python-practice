income = []
expense = []

while True:
    print("\n1.收入 2.支出 3.結算 4.離開")
    choice = input("請選擇: ")

    if choice == "1":
        income.append(int(input("輸入收入: ")))

    elif choice == "2":
        expense.append(int(input("輸入支出: ")))

    elif choice == "3":
        print("總收入:", sum(income))
        print("總支出:", sum(expense))
        print("結餘:", sum(income) - sum(expense))

    elif choice == "4":
        print("結束程式")
        break
