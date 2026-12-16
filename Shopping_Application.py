# Simple Shopping Application

shopping_list = []

while True:
    print("\n--- SHOPPING APP ---")
    print("1. Add Item")
    print("2. Delete Item")
    print("3. Show All Items")
    print("4. Total Count")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    # 1. ADD ITEM
    if choice == "1":
        item = input("Enter item name to add: ")
        shopping_list.append(item)
        print(f"{item} added successfully!")

    # 2. DELETE ITEM
    elif choice == "2":
        item = input("Enter item name to delete: ")
        if item in shopping_list:
            shopping_list.remove(item)
            print(f"{item} deleted successfully!")
        else:
            print(f"{item} not found in list!")

    # 3. SHOW ALL ITEMS
    elif choice == "3":
        if len(shopping_list) == 0:
            print("Shopping list is empty!")
        else:
            print("\nYour Shopping List:")
            for i, item in enumerate(shopping_list, start=1):
                print(f"{i}. {item}")

    # 4. TOTAL COUNT
    elif choice == "4":
        print(f"Total items in list: {len(shopping_list)}")

    # 5. EXIT
    elif choice == "5":
        print("Thank you! Exiting...")
        break

    else:
        print("Invalid choice! Please enter 1 to 5")