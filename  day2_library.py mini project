#library.py
class Book :
    def __init__(self,title,author,pages):
        self.title=title
        self.author=author
        self.pages=pages
    def __str__(self):
        return f"{self.title} by {self.author},{self.pages} pages "
s = Book("Godaan", "Premchand", 312)
print(s)
class Library :
    def __init__(self):
        self.books=[]
    def add_book(self,book):
        self.books.append(book)
    def show_all(self):
        if len(self.books) ==0 :
            print ("The shelf is empty")
        for i, book in enumerate(self.books,start=1):
            print(f"{i},{book}")
    def remove_book(self,title):
        for books in self.books :
            if title.lower() ==books.title.lower() :
                self.books.remove(books)
                return True 
        return False 
    def find_by_author(self,name) :
        found=[]
        for books in self.books :
            if name.lower() in books.author.lower():
                found.append(books)
        return found 
    def authors(self):
        auth=set()
        for book in self.books :
            auth.add(book.author)
        return auth
    def total_pages(self):
        count=0
        for book in self.books :
            count+=book.pages
        return count 
lib=Library()
while True :
    print("1. Add  2. Remove  3. Search by author  4. Show all  5. Quit")
    choice = input("Enter your choice: ")
    if choice == "1" :
        new_book = input("Title: ")
        new_author = input("Author: ")
        new_pages = int(input("Pages: "))
        lib.add_book(Book(new_book, new_author, new_pages))
        print("Book added")
    elif choice == "2" :
        title = input("Title to remove: ")
        if lib.remove_book(title) :
            print("Book removed")
        else :
            print("No such book")
    elif choice == "3" :
        name = input("Author name: ")
        found = lib.find_by_author(name)
        if len(found) == 0 :
            print("None found")
        for book in found :
            print(book)
    elif choice == "4" :
        lib.show_all()
    elif choice == "5" :
        break
    else :
        print("Wrong choice")
        

