# A module with the EBook class: an e-book that can be opened, closed and read page by page.

class EBook:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 1
        self.is_open = False

    def open(self):
        self.is_open = True

    def close(self):
        self.is_open = False

    def next_page(self):
        if not self.is_open:
            print("The book is closed. Open it first.")
        elif self.current_page < self.pages:
            self.current_page += 1

    def previous_page(self):
        if not self.is_open:
            print("The book is closed. Open it first.")
        elif self.current_page > 1:
            self.current_page -= 1

    def show_status(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Page: {self.current_page} of {self.pages}")
        print("Status: open" if self.is_open else "Status: closed")
