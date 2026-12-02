# A main program that creates an e-book, reads it and tries to read it while it is closed.

from ebook import EBook

def main():
    # object creation: title, author, number of pages
    book = EBook("Dune", "Frank Herbert", 412)
    book.show_status()

    book.open()
    book.next_page()
    book.next_page()
    book.next_page()
    book.show_status()

    book.close()
    book.next_page()  # should print the message that the book is closed
    book.show_status()

if __name__ == "__main__":
    main()
