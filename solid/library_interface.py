from abc import ABC, abstractmethod
from book import Book

class LibraryInterface(ABC):
    @abstractmethod
    def add_book(self, title, author, year):
        pass
    def remove_book(self, title: str):
        pass
    def show_books(self):
        pass