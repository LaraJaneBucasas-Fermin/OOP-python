class book:
    def __init__(self, title,):
        self.title = title


class title(book):
    def read(self):
        print("reading the book named:",self.title)
    
book1= title("The Great Gatsby")
print("Book Title:", book1.title)
book1.read()