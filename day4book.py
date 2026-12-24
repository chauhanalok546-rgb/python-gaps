class Book :
    def __init__(self,title,author,pages):
        self.title=title
        self.author=author
        self.pages=pages
    def __str__(self):
        return f"{self.title} by {self.author},{self.pages} pages "
    def read_time(self):
        return self.pages*2
s = Book("Godaan", "Premchand", 312)
print(s)
class EBook(Book):
    def __init__(self,title,author,pages,size_mb):
        super().__init__(title,author,pages)
        self.size_mb =size_mb 
    def __str__(self):
        return super().__str__() +f"[e-book,{self.size_mb} MB]"
class AudioBook(Book):
    def __init__(self,title,author,pages,hours):
        super().__init__(title,author,pages)
        self.hours=hours
    def __str__(self):
        return super().__str__()+ f"[audio, {self.hours} h]"
    def read_time(self):
        return self.hours*60
if __name__ == "__main__":
    b = Book("Godaan", "Premchand", 312)
    e = EBook("Nirmala", "Premchand", 200, 2.5)
    a = AudioBook("Malgudi Days", "R.K. Narayan", 256, 7)
    print(b)
    print(e)
    print(a)
    print(a.read_time())
    