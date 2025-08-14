from library_interface import LibraryInterface
from book import Book
from library import Library
import logging

logger = logging.getLogger(__name__)

class LibraryManager(LibraryInterface):
    def __init__(self, library: Library):
        self.library = library

    def add_book(self, title, author, year):
        book = Book(title, author, year)

        self.library.books.append(book)

        logger.info('Successfully added a book!')
    def remove_book(self, title: str):
        if not self.library.books:
            logger.info('No books found!')
            return

        for book in self.library.books:
            if book.title == title:
                self.library.books.remove(book)
                logger.info('Successfully removed a book!')
                break
    def show_books(self):
        if not self.library.books:
            logger.info('There are no books!')
            return

        for book in self.library.books:
            logger.info(f'Title: {book.title}, Author: {book.author}, Year: {book.year}')