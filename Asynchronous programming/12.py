class Book:
    def __init__(self, bookid, title):
        self.bookid = bookid
        self.title = title
        self.available = True

    def issue_book(self):
        if self.available:
            self.available = False
            print("Book issued")
        else:
            print("Book not available")

    def return_book(self):
        self.available = True
        print("Book returned")

    def display(self):
        print("Book ID:", self.bookid)
        print("Title:", self.title)
        print("Available:", self.available)

b1 = Book(1, "Python Programming")
b1.display()
b1.issue_book()
b1.display()
b1.return_book()
