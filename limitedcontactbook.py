contacts = {}

def add_contact():

    name = input("Enter name: ")
    number = input("Enter number: ")

    contacts[name] = number

    print("Contact Added")

def view_contacts():

    for name, number in contacts.items():
        print(name, ":", number)

def search_contact():

    search = input("Enter name: ")

    if search in contacts:
        print(search, ":", contacts[search])

    else:
        print("Contact Not Found")

while True:

    print("\n1. Add")
    print("2. View")
    print("3. Search")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_contact()

    elif choice == '2':
        view_contacts()

    elif choice == '3':
        search_contact()

    elif choice == '4':
        break

    else:
        print("Invalid Choice")