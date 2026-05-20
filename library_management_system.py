while True:
    print("===== Library Management System =====")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. View Books")
    print("6. View Members")
    print("7. View Loans")
    print("8. Exit")
    choice = input("Choose an option: ")
    
    if choice == "8":
        print("Exiting program...")
        break
    elif choice == "1":
        print("You selected: Add Book")
    elif choice == "2":
        print("You selected: Register Member")
    elif choice == "3":
        print("You selected: Borrow Book")
    elif choice == "4":
        print("You selected: Return Book")
    elif choice == "5":
        print("You selected: View Books")
    elif choice == "6":
        print("You selected: View Members")
    elif choice == "7":
        print("You selected: View Loans")
    else:
        print("Invalid option. Please choose 1-8.")