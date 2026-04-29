import tkinter as tk
from tkinter import messagebox
import Book as b
import Library as l

class LibraryGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Library Management System")
        self.library = l.Library()
        root.geometry("2000x1000")
        self.breaker=tk.Label(root, text="my personaaaaal liberarrry mangement",width=50,height=10,fg="black")
        self.breaker.grid()
        self.title_label = tk.Label(root, text="  Title: ",bg="black",fg="yellow",width="30")
        self.title_label.grid(row=40, column=96, padx=50, pady=50)
        self.title_entry = tk.Entry(root)
        self.title_entry.grid(row=40, column=97, padx=50, pady=50)
        self.author_label = tk.Label(root, text="Author:",bg="black",fg="yellow",width="30")
        self.author_label.grid(row=41, column=96, padx=50, pady=50)
        self.author_entry = tk.Entry(root)
        self.author_entry.grid(row=41, column=97, padx=50, pady=50)
        self.genre_label = tk.Label(root, text="Genre:",bg="black",fg="yellow",width="30")
        self.genre_label.grid(row=42, column=96, padx=50, pady=50)
        self.genre_entry = tk.Entry(root)
        self.genre_entry.grid(row=42, column=97, padx=50, pady=50)
        self.year_label = tk.Label(root, text="Year:",bg="black",fg="yellow",width="30")
        self.year_label.grid(row=43, column=96, padx=50, pady=50)
        self.year_entry = tk.Entry(root)
        self.year_entry.grid(row=43, column=97, padx=50, pady=50)
        self.add_button = tk.Button(root, text=" Add Book", command=self.add_book,bg="black",fg="white")
        self.add_button.grid(row=50, column=98, columnspan=2, padx=10)
        self.remove_button = tk.Button(root, text="Remove Book", command=self.remove_book,bg="black",fg="white")
        self.remove_button.grid(row=50, column=108, columnspan=2, padx=20)
        self.search_button = tk.Button(root, text="Search Book", command=self.search_book,bg="black",fg="white")
        self.search_button.grid(row=50, column=116, columnspan=2, padx=30)
        self.display_button = tk.Button(root, text="Display Books", command=self.display_books,bg="black",fg="white")
        self.display_button.grid(row=50, column=118, columnspan=2, padx=40)

    def add_book(self):
        title = self.title_entry.get()
        author = self.author_entry.get()
        genre = self.genre_entry.get()
        year = self.year_entry.get()

        if title and author and genre and year:
            self.library.add_book(b.Book(title, author, genre, year))
            messagebox.showinfo("Success", f"Book '{title}' added successfully!")
            self.clear_entries()
        else:
            messagebox.showwarning("Input Error", "Please fill in all fields.")

    def remove_book(self):
        title = self.title_entry.get()
        if title :
            if self.library.search_book(title):
             self.library.remove_book(title)
             messagebox.showinfo("Success", f"Book '{title}' removed successfully!")
             self.clear_entries()
            else:
             messagebox.showwarning("Input Error", "book was not found.")
        else:
            messagebox.showwarning("Input Error", "Please enter a title to remove.")

    def search_book(self):
        keyword = self.title_entry.get()
        if keyword:
            if self.library.search_book(keyword):
             messagebox.showinfo("Success",f"book {keyword} was found in the library ")
            else:
                messagebox.showwarning("Input Error", "book was not found.")
        else:
            messagebox.showwarning("Input Error", "Please enter a title or author to search.")

    def display_books(self):
        books = self.library.book_list
        if books:
            book_list = "\n".join(str(book) for book in books)
            messagebox.showinfo("Library Books", book_list)
        else:
            messagebox.showinfo("Library Books", "The library is empty.")

    def clear_entries(self):
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.genre_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)

if __name__ == "__main__":
 root = tk.Tk()
 app = LibraryGUI(root)
 root.mainloop()