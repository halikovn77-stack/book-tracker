"""Модуль для работы с хранилищем данных (JSON файл)"""
# редактирование

import json
import os
from typing import List, Tuple
from models import Book


class BookStorage:
    """Класс для управления хранением книг"""
    
    def __init__(self, filename: str = 'books.json'):
        self.filename = filename
        self._ensure_file_exists()
    
    def _ensure_file_exists(self) -> None:
        """Создает файл, если он не существует"""
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump([], f, ensure_ascii=False, indent=2)
    
    def load_books(self) -> List[Book]:
        """Загружает список книг из JSON файла"""
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                books_data = json.load(f)
                return [Book.from_dict(book) for book in books_data]
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def save_books(self, books: List[Book]) -> None:
        """Сохраняет список книг в JSON файл"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            books_data = [book.to_dict() for book in books]
            json.dump(books_data, f, ensure_ascii=False, indent=2)
    
    def add_book(self, book: Book) -> None:
        """Добавляет новую книгу в хранилище"""
        books = self.load_books()
        books.append(book)
        self.save_books(books)
    
    def get_all_books(self) -> List[Book]:
        """Возвращает все книги"""
        return self.load_books()
    
    def delete_book_by_index(self, index: int) -> Tuple[bool, str]:
        """Удаляет книгу по индексу (1-based для пользователя)"""
        books = self.load_books()
        if 1 <= index <= len(books):
            deleted_book = books.pop(index - 1)
            self.save_books(books)
            return True, deleted_book.title
        return False, ""
    
    def delete_book_by_author_title(self, author: str, title: str) -> Tuple[bool, str]:
        """Удаляет книгу по автору и названию"""
        books = self.load_books()
        for i, book in enumerate(books):
            if book.author.lower() == author.lower() and book.title.lower() == title.lower():
                deleted_book = books.pop(i)
                self.save_books(books)
                return True, deleted_book.title
        return False, ""
    
    def find_books_by_author(self, author: str) -> List[Book]:
        """Находит книги по автору (частичное совпадение)"""
        books = self.load_books()
        return [book for book in books if author.lower() in book.author.lower()]