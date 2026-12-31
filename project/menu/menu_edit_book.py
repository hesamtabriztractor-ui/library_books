def show_menu():
    print("1.title")
    print("2.page")
    print("3.author")
def get_menu():
    while True:
        menu=input("Enter your choice: ")
        if menu.isdigit():
            return int(menu)
        else:
            print("Please enter a valid choice.")
