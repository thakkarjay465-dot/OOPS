class Book:
    def __init__(self, title):
        self.title = title
        self._borrowed = False
        
    @property
    def is_borrowed(self):
        return self._borrowed

    def borrow(self):
        if self._borrowed:
            raise ValueError("Already borrowed")
        self._borrowed = True

    def give_back(self):
        if not self._borrowed:
            raise ValueError("Nobody borrowed this book")
        self._borrowed = False
        
book = Book("Atomic Habits")
print(book.title)
print(book.is_borrowed)

book.borrow()
print(book.is_borrowed)   # True
book.borrow()             # should give your error