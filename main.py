from day3book import Book, EBook, AudioBook
from day3library import Library

lib = Library()
lib.load("books.txt")

while True:
    print("1. Add book")
    print("2. Add e-book")
    print("3. Add audiobook")
    print("4. Show all")
    print("5. Show e-books")
    print("6. Total read time")
    print("7. Quit")
    choice = input("Choose: ")

    if choice == "1":
        title = input("Title: ")
        author = input("Author: ")
        pages = int(input("Pages: "))
        lib.add_book(Book(title, author, pages))
    elif choice == "2":
        title = input("Title: ")
        author = input("Author: ")
        pages = int(input("Pages: "))
        size_mb = float(input("Size in MB: "))
        lib.add_book(EBook(title, author, pages, size_mb))
    elif choice == "3":
        title = input("Title: ")
        author = input("Author: ")
        pages = int(input("Pages: "))
        hours = int(input("Hours: "))
        lib.add_book(AudioBook(title, author, pages, hours))
    elif choice == "4":
        lib.show_all()
    elif choice == "5":
        for book in lib.ebooks():
            print(book)
    elif choice == "6":
        print(lib.total_read_time())
    elif choice == "7":
        lib.save("books.txt")
        print(f'Saved, Bye!')
        break
    else:
        print("Wrong choice")