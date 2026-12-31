from project.helper.library_handler import add_new_book, show_all_books, edit_book, search_book, remove_book, borrow_book, \
    retrieving_book, show_borrow_books
from project.menu.menu_library import show_menu, get_menu

while True:
    show_menu()
    menu=get_menu()
    match menu:
        case 1:
            add_new_book()
        case 2:
            show_all_books()
        case 3:
            search_book()
        case 4:
            edit_book()
        case 5:
            remove_book()
        case 6:
            borrow_book()
        case 7:
            retrieving_book()
        case 8:
            show_borrow_books()
        case 9:
            break
        case _:
            print("Please enter a valid option")


