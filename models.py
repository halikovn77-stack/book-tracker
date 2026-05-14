"""Модуль моделей данных для трекера книг"""
# редактирование 2

from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Any


@dataclass
class Book:
    """Класс, представляющий книгу"""
    author: str
    title: str
    rating: int
    date_read: str
    
    def to_dict(self) -> Dict[str, Any]:
        """Преобразует объект Book в словарь для JSON"""
        return {
            'author': self.author,
            'title': self.title,
            'rating': self.rating,
            'date_read': self.date_read
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Book':
        """Создает объект Book из словаря"""
        return cls(
            author=data['author'],
            title=data['title'],
            rating=data['rating'],
            date_read=data['date_read']
        )
    
    @classmethod
    def from_user_input(cls, author: str, title: str, rating: int, date_read: str) -> 'Book':
        """Создает книгу из пользовательского ввода с валидацией"""
        # Валидация автора и названия
        if not author or not author.strip():
            raise ValueError("Автор не может быть пустым")
        if not title or not title.strip():
            raise ValueError("Название не может быть пустым")
        
        # Валидация оценки (1-5)
        if not isinstance(rating, int) or not 1 <= rating <= 5:
            raise ValueError("Оценка должна быть целым числом от 1 до 5")
        
        # Валидация формата даты (ГГГГ-ММ-ДД)
        try:
            datetime.strptime(date_read, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Неверный формат даты. Используйте ГГГГ-ММ-ДД")
        
        return cls(author.strip(), title.strip(), rating, date_read)
    
    def __str__(self) -> str:
        """Строковое представление книги"""
        return f"{self.title} - {self.author} (Оценка: {self.rating}/5, Прочитана: {self.date_read})"