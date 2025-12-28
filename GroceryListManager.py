grocery_list=[]
task=0
while task!=6:
    print("GROCERY MANAGER".center(40,'-'))
    print("""1. View items
2. Add item
3. Remove item
4. Sort list
5. Search item
6. Exit""")
    print("-"*40)
    while True:
        try:
            task=input("Enter your choice (1-6): ")
            task=int(task)
            break
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 6.") 
    if task==1:
        if not grocery_list:
            print("Your grocery list is empty.")
        else:
            print("Your Grocery List:")
            for index, item in enumerate(grocery_list, start=1):
                print(f"{index}. {item}")
    elif task==2:
        item=input("Enter the item to add: ")
        grocery_list.append(item)
        print(f"'{item}' has been added to your grocery list.")
    elif task==3:
        item=input("Enter the item to remove: ")
        if item in grocery_list:
            grocery_list.remove(item)
            print(f"'{item}' has been removed from your grocery list.")
        else:
            print(f"'{item}' is not in your grocery list.")
    elif task==4:
        grocery_list.sort()
        print("Your grocery list has been sorted.") 
        print("Sorted Grocery List:")
        for index, item in enumerate(grocery_list, start=1):
            print(f"{index}. {item}")
    elif task==5:
        item=input("Enter the item to search for: ")
        if item in grocery_list:
            print(f"'{item}' is in your grocery list at position {grocery_list.index(item)+1}.")
        else:
            print(f"'{item}' is not in your grocery list.")
    elif task==6:
        print("Exiting Grocery List Manager. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 6.")