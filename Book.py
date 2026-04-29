class Book:
    def __init__(self,title,author,genre, publish_year):
        self.title = title
        self.author = author
        self.genre = genre
        self.publish_year = publish_year

    def __str__(self):
        return f"{self.title} by {self.author} ({self.genre}, {self.publish_year})"

