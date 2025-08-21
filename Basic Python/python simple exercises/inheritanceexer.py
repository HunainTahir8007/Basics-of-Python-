class lib:
    def __init__(self):
        self.no_books=0
        self.book=[]
    def add(self,name):
       self.book.append(name)
       self.no_books=self.no_books+1
    
    def print_book(self):
        if not self.book:
            print("no books in the library ")
        else:
            print("books in the library")
        for i in self.book:
            print(f"{i}")
    def getnoofboooks(self):
        return self.no_books
    
obj=lib()
obj.add("english")
obj.print_book()
print(obj.getnoofboooks())



