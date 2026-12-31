# Library Management System

A simple Library Management System built with Python. This project allows users to manage books, search and edit book information, and handle borrowing and returning operations.

## Features

- Add new books
- Display all registered books
- Search for books by title
- Edit book information (title, page count, and author)
- Remove books from the library
- Prevent duplicate book registration
- Borrow books
- Return borrowed books
- Display currently borrowed books
- Prevent editing or deleting books that are currently borrowed
- Store book information in an Excel file

## Technologies Used

- Python
- Pandas
- OpenPyXL
- Object-Oriented Programming (OOP)

## Project Structure

```text
Library-Management-System/
│
├── project/
│   ├── helper/
│   │   └── library_handler.py
│   │
│   ├── menu/
│   │   ├── menu_library.py
│   │   └── menu_edit_book.py
│   │
│   └── system/
│       ├── read_write.py
│       └── time_b_r.py
│
├── data/
│   └── book.xlsx
│
└── main.py
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd Library-Management-System
```

3. Install the required libraries:

```bash
pip install pandas openpyxl
```

4. Run the application:

```bash
python main.py
```

## How to Use

After running the program, you will see the main menu:

1. Add a new book
2. Show all books
3. Search for a book
4. Edit book information
5. Remove a book
6. Borrow a book
7. Return a book
8. View borrowed books
9. Exit

Choose an option to perform the desired operation.

## Data Storage

Book information is stored in an Excel file using Pandas and OpenPyXL.

Each book contains the following information:

- Title
- Page count
- Author
- Borrow date
- Return date

## Purpose

This project was developed as a Python practice project to improve programming skills, logical thinking, working with functions and modules, file handling, Pandas, and Object-Oriented Programming.

## Author

Developed by Hesam
