def show_menu():
    print("Welcome to the menu library")
    print("1.add new book")
    print("2.show books")
    print("3.search book ")
    print("4.edit book")
    print("5.remove book")
    print("6.borrow  book")
    print("7.retrieving the book")
    print("8.View borrowed books")
    print("9. Exit")
def get_menu():
    while True:
        menu=input("Enter your choice: ")
        if menu.isdigit():
            return int(menu)
        else:
            print("Please enter a valid choice")
