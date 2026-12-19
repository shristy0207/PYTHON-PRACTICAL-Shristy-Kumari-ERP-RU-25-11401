
# Name:
# Roll No:
# Unit: 3
# Question: 3.3

from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        self.fine = 0


class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.members = []
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        if days > 0:
            cls.loan_days = days

    def add_book(self, book):
        self.books.append(book)

    def add_member(self, member):
        self.members.append(member)

    def search_book(self, keyword):
        for book in self.books:
            if (keyword.lower() in book.title.lower()
                or keyword.lower() in book.author.lower()):
                print(book.title, "-", book.author,
                      "- Available:", book.available)

    def issue_book(self, book, member):

        if not book.available:
            print("Book is not available.")

        elif len(member.borrowed_books) >= 3:
            print("Borrowing limit reached.")

        else:
            book.available = False
            member.borrowed_books.append(book)
            self.transactions.append(
                member.name + " borrowed " + book.title
            )
            print("Book issued successfully.")

    def return_book(self, book, member, late_days=0):

        if book in member.borrowed_books:
            book.available = True
            member.borrowed_books.remove(book)

            fine = max(0, late_days) * 2
            member.fine += fine

            self.transactions.append(
                member.name + " returned " + book.title
            )

            print("Book returned successfully.")
            print("Fine: Rs.", fine)

        else:
            print("Book was not borrowed by this member.")


# Main program
library = Library()

book1 = Book("1234567890", "Python Programming", "John")
book2 = Book("1234567891", "Data Science", "David")

member1 = Member(101, "Rahul")

library.add_book(book1)
library.add_book(book2)
library.add_member(member1)

print("--- LIBRARY MANAGEMENT ---")

print("\nSearching Book:")
library.search_book("Python")

print("\nIssuing Book:")
library.issue_book(book1, member1)

print("\nReturning Book:")
library.return_book(book1, member1, 2)

print("\nMember Fine:", member1.fine)

print("\nTransaction History:")
for transaction in library.transactions:
    print(transaction)
