class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    def __str__(self):
        return f"{self.title} by {self.author}, {self.pages} pages"
    def read_time(self):
        return self.pages * 2
    def to_line(self):
        return f"book|{self.title}|{self.author}|{self.pages}"

class EBook(Book):
    def __init__(self, title, author, pages, size_mb):
        super().__init__(title, author, pages)
        self.size_mb = size_mb
    def __str__(self):
        return super().__str__() + f" [e-book, {self.size_mb} MB]"
    def to_line(self):
        return f"ebook|{self.title}|{self.author}|{self.pages}|{self.size_mb}"

class AudioBook(Book):
    def __init__(self, title, author, pages, hours):
        super().__init__(title, author, pages)
        self.hours = hours
    def __str__(self):
        return super().__str__() + f" [audio, {self.hours} h]"
    def read_time(self):
        return self.hours * 60
    def to_line(self):
        return f"audio|{self.title}|{self.author}|{self.pages}|{self.hours}"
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
    def ebooks(self):
        l=[]
        for book in self.books :
            if isinstance(book, EBook):
                l.append(book)
        return l
    def total_read_time(self):
        total=0
        for books in self.books :
            total+=books.read_time()
        return total
    def save(self,filename):
        with open(filename,"w") as f :
            for book in self.books :
                f.write(book.to_line()+"\n")
    def load(self, filename):
        try:
            with open(filename) as f:
                for line in f:
                    parts = line.strip().split("|")
                    kind = parts[0]
                    title = parts[1]
                    author = parts[2]
                    pages = int(parts[3])
                    if kind == "book":
                        self.add_book(Book(title, author, pages))
                    elif kind == "ebook":
                        self.add_book(EBook(title, author, pages, float(parts[4])))
                    elif kind == "audio":
                        self.add_book(AudioBook(title, author, pages, int(parts[4])))
        except FileNotFoundError:
            print("No saved books yet, starting empty.")
    def ask_int(prompt):
        while True:
            try:
                return int(input(prompt))
            except ValueError:
                print("Please type a whole number.")
    def ask_float(prompt):
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Please type a number.")