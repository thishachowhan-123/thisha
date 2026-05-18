# in this method we can store more than 10 with using Dictionary and Loop in this program

contacts = {}

while True:

    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Add Contact
    if choice == '1':

        name = input("Enter contact name: ")
        number = input("Enter phone number: ")

        contacts[name] = number

        print("Contact added successfully")

    # View Contacts
    elif choice == '2':

        if contacts:

            print("\nSaved Contacts:")

            for name, number in contacts.items():
                print(name, ":", number)

        else:
            print("No contacts found")

    # Search Contact
    elif choice == '3':

        search_name = input("Enter name to search: ")

        if search_name in contacts:
            print(search_name, ":", contacts[search_name])

        else:
            print("Contact not found")

    # Delete Contact
    elif choice == '4':

        delete_name = input("Enter name to delete: ")

        if delete_name in contacts:

            del contacts[delete_name]

            print("Contact deleted successfully")

        else:
            print("Contact not found")

    # Exit
    elif choice == '5':

        print("Exiting Contact Book")
        break

    # Invalid Input
    else:
        print("Invalid choice")