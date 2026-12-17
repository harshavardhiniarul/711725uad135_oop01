
from book import Book
from ebook import EBook
from errors import LibraryError
from library import Library
from member import Member

# Create library
library = Library("Campus Library")

# Add books
library.add(Book("Fluent Python", "Luciano Ramalho", 2))
library.add(Book.from_line("Automate the Boring Stuff;Al Sweigart;1"))
library.add(EBook("Python Tricks", "Dan Bader", 5))

# Create member
asha = Member("Asha", 2)

# Books to borrow
wanted = [
    "Automate the Boring Stuff",
    "Automate the Boring Stuff",
    "Python Tricks",
    "Fluent Python",
    "Dune"
]

# Try lending books
for title in wanted:
    try:
        loan = library.lend(title, asha)
        print("Lent:", loan)

    except LibraryError as error:
        print(type(error).__name__ + ":", error)

# Display borrowed book count
print(asha.name, "has", len(asha.books), "books")
