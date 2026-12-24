from day3book import EBook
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
            
