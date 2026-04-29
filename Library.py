

import Book as b
import csv


class Library :
    def __init__(self,filename="library.csv"):
     self.book_list =[]
     self.filename = filename
     self.load_books()

    def add_book(self,book):
       self.book_list.append(book)
       self.save_books()
       print(f"book {book.title} was added to the library")


    def remove_book(self, title):
        for book in self.book_list:
            if book.title.lower() == title.lower():
              self.book_list.remove(book)
              self.save_books()
              print("Book removed successfully!")
              return True
        print("Book not found!")
        return False

    def search_book(self,name):
        for book in self.book_list:
            if name.lower()==book.title.lower() or name.lower()==book.author.lower() :
                print(f"book {book.title} was found in the library")
                print(f"his title is {book.title}, his author is {book.author} , his genre is {book.genre} , his publishing year is {book.publish_year} " )
                return True

        print(f"book {name} was not found")

    def display_books(self):
        if not self.book_list:
            print("Library is empty.")
        else:
            for book in self.book_list:
                print(book)


    def save_books(self):
        with open(self.filename, "w", newline="",encoding="utf-8") as file:
          writer = csv.writer(file)
          writer.writerow(["Title", "Author", "Genre", "Year"])
          for book in self.book_list:
            writer.writerow([book.title, book.author, book.genre, book.publish_year])


    def load_books(self):
       try:
           with open(self.filename, "r") as file:
             reader = csv.reader(file)
             next(reader)  # Skip header
             for row in reader:
                if row:
                    self.book_list.append(b.Book(row[0], row[1], row[2], row[3]))
       except FileNotFoundError :
           print("No previous library data found. Starting fresh!")






