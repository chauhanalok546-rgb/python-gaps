#inheritance

# class Book:
#     def __init__(self, title, pages):
#         self.title = title
#         self.pages = pages
#     def __str__(self):
#         return f"{self.title}, {self.pages} pages"
#     def read_time(self):
#         return self.pages * 2      # minutes to read
# class AudioBook(Book):
#     def __init__(self,title,pages,hours):
#         super().__init__(title,pages)
#         self.hours=hours
#     def __str__(self):
#         return super().__str__() + f',{self.hours}'
#     def read_time(self):
#         return self.hours * 60
# b = Book("Godaan", 312)
# a = AudioBook("Malgudi Days", 256, 7)
# print(a.title, a.pages, a.hours)
# print(b)
# print(a)
# print(b.read_time(), a.read_time())

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def __str__(self):
        return f"{self.name}: {self.marks} marks"
class Topper(Student) :
    def __init__(self,name,marks,rank):
        super().__init__(name,marks)
        self.rank=rank
    def __str__(self):
        return super().__str__() + f" (rank {self.rank})"
s = Student("Alok", 85)
t = Topper("Riya", 98, 1)
print(s)
print(t)