import pandas as pd
from project.menu.menu_edit_book import show_menu, get_menu
from project.system.read_write import ToExcel
from project.system.time_b_r import Time


def add_new_book():
    while True:
        title = input("Enter book title: ").strip()
        if title:
            break
        else:
            print("Please enter a valid book title.")
    while True:
        page = input("Enter book page: ")
        if page.isdigit() and int(page) > 0:
            page = int(page)
            break
        else:
            print("Please enter a valid book page.")
    while True:
        author = input("Enter book author: ").strip()
        if author:
            break
        else:
            print("Please enter a valid book author.")
    data = ToExcel.read_from_excel()
    for index, row in data.iterrows():
        if row['title'].lower() == title.lower() and row['page']==page and row['author'].lower()==author.lower():
            print("This book has already been registered.")
            break
    else:
        my_book = {
            'title': title,
            'page': page,
            'author': author,
            'borrow_time': '',
            'retrieving_time': '',
        }
        ToExcel.write_to_excel(my_book)
        print(ToExcel.read_from_excel())


def show_all_books():
    data = ToExcel.read_from_excel()
    num = 1
    for index, row in data.iterrows():
        print(f"{num}.book:{row['title']}\npage:{row['page']}\nauthor:{row['author']}")
        num += 1


def search_book():
    book_name = input("Enter book title: ")
    data = ToExcel.read_from_excel()
    num = 1
    found=False
    for index, row in data.iterrows():
        if row['title'].lower() == book_name.lower():
            print(f"{num}.book:{row['title']}\npage:{row['page']}\nauthor:{row['author']}")
            num += 1
            found=True
    if not found:
        print("Book not found")



def edit_book():
    while True:
        show_menu()
        menu = get_menu()

        while True:
            old_title = input("Enter book title: ").strip()
            if old_title:
                break
            else:
                print("Please enter a valid book title.")
        data = ToExcel.read_from_excel()
        can_edit=False
        for index, row in data.iterrows():
            if row['title'].lower() == old_title.lower():
                if pd.isna(row['borrow_time']):
                    index_title = index
                    index_page = index
                    index_author = index
                    can_edit=True
                else:
                    print("book the borrowed")
                break
        else:
            print("Please enter a valid book title.")
            continue
        if can_edit:
            match menu:
                case 1:
                    while True:
                        new_title = input("Enter book new title: ").strip()
                        if new_title:
                            break
                        else:
                            print("Please enter a valid book title.")
                    ToExcel.edit_data(index_title, new_title, 'title')
                case 2:
                    while True:
                        new_page = input("Enter book new page: ")
                        if new_page.isdigit():
                            new_page = int(new_page)
                            break
                    ToExcel.edit_data(index_page, new_page, 'page')
                case 3:
                    while True:
                        new_author = input("Enter book new author: ").strip()
                        if new_author:
                            break
                        else:
                            print("Please enter a valid book author.")
                    ToExcel.edit_data(index_author, new_author, 'author')
                case _:
                    print("please enter a valid book title.")


            qst=input("Do you have another version?(y/n)")
            if qst.lower()=='n':
                break


def remove_book():
    data = ToExcel.read_from_excel()

    while True:
        title = input("Enter book title: ")
        if title:
            break
        else:
            print("Please enter a valid book title.")
    for index, row in data.iterrows():
        if row['title'].lower() == title.lower():
            if  pd.isna(row['borrow_time']):
                ToExcel.remove_data(index)

            else:
                print("book the borrowed")
            break
    else:
        print("Please enter a valid book title.")


def borrow_book():
    data = ToExcel.read_from_excel()
    data['borrow_time'] = data['borrow_time'].astype('object')
    while True:
        title = input("Enter book title: ")
        if title:
            break
        else:
            print("Please enter a valid book title.")
    for index, row in data.iterrows():
        if row['title'].lower() == title.lower():
            if not pd.isna(row['retrieving_time']):
                ToExcel.edit_data(index, '', 'retrieving_time')


            if pd.isna(row['borrow_time']):
                ToExcel.edit_data(index, Time.today(), 'borrow_time')

            else:
                print("book the borrowed")
            break
    else:
        print("book the not found")



def retrieving_book():
    data = ToExcel.read_from_excel()
    data['retrieving_time'] = data['retrieving_time'].astype('object')
    while True:
        title = input("Enter book title: ")
        if title:
            break
        else:
            print("Please enter a valid book title.")
    for index, row in data.iterrows():
        if row['title'].lower() == title.lower():
            if not pd.isna(row['borrow_time']):
                ToExcel.edit_data(index, '', 'borrow_time')
                ToExcel.edit_data(index, Time.today(), 'retrieving_time')

            else:
                print("book not borrowed")
            break
    else:
        print("Please enter a valid book title.")


def show_borrow_books():
    data = ToExcel.read_from_excel()
    found = False
    for index, row in data.iterrows():
        if not pd.isna(row['borrow_time']):
            print(f"{row['title']}")
            found = True
    if not found:
        print("Please enter a valid book title.")

