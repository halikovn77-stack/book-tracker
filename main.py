"""Главный модуль CLI-утилиты Трекер прочитанных книг"""
# редактирование

from datetime import datetime
from models import Book
from storage import BookStorage
from stats import BookStats


def print_menu():
    """Выводит меню приложения"""
    print("\n" + "="*50)
    print("        📚 ТРЕКЕР ПРОЧИТАННЫХ КНИГ")
    print("="*50)
    print("1. Добавить книгу")
    print("2. Показать все книги")
    print("3. Показать среднюю оценку")
    print("4. Статистика по авторам")
    print("5. Удалить книгу")
    print("6. Выход")
    print("-"*50)


def add_book_ui(storage: BookStorage):
    """Интерфейс добавления книги"""
    print("\n📖 Добавление новой книги")
    print("-" * 30)
    
    try:
        author = input("Автор: ").strip()
        if not author:
            print("❌ Ошибка: Автор не может быть пустым")
            return
        
        title = input("Название: ").strip()
        if not title:
            print("❌ Ошибка: Название не может быть пустым")
            return
        
        try:
            rating = int(input("Оценка (1-5): ").strip())
        except ValueError:
            print("❌ Ошибка: Оценка должна быть числом")
            return
        
        date_read = input("Дата прочтения (ГГГГ-ММ-ДД): ").strip()
        if not date_read:
            date_read = datetime.now().strftime("%Y-%m-%d")
        
        book = Book.from_user_input(author, title, rating, date_read)
        storage.add_book(book)
        print(f"✅ Книга '{title}' успешно добавлена!")
        
    except ValueError as e:
        print(f"❌ Ошибка: {e}")
    except Exception as e:
        print(f"❌ Непредвиденная ошибка: {e}")


def show_all_books_ui(storage: BookStorage):
    """Интерфейс показа всех книг"""
    books = storage.get_all_books()
    
    print("\n📚 Список всех книг")
    print("-" * 40)
    
    if not books:
        print("   Пока нет добавленных книг")
        return
    
    for i, book in enumerate(books, 1):
        print(f"{i}. {book}")


def show_average_rating_ui(storage: BookStorage):
    """Интерфейс показа средней оценки"""
    books = storage.get_all_books()
    stats = BookStats()
    avg_rating = stats.get_average_rating(books)
    count = stats.get_total_books_count(books)
    
    print("\n⭐️ СТАТИСТИКА ОЦЕНОК")
    print("-" * 30)
    print(f"Всего книг: {count}")
    print(f"Средняя оценка: {avg_rating}/5")
    
    if avg_rating >= 4:
        print("🏆 Отличный результат!")
    elif avg_rating >= 3:
        print("👍 Неплохо!")
    else:
        print("📖 Можно читать больше хороших книг!")


def show_author_stats_ui(storage: BookStorage):
    """Интерфейс показа статистики по авторам"""
    books = storage.get_all_books()
    stats = BookStats()
    author_stats = stats.get_stats_by_author(books)
    
    print("\n👨‍💼 СТАТИСТИКА ПО АВТОРАМ")
    print("-" * 40)
    
    if not author_stats:
        print("   Нет данных для статистики")
        return
    
    for author, data in sorted(author_stats.items()):
        print(f"\n📌 {author}:")
        print(f"   • Книг: {data['count']}")
        print(f"   • Средняя оценка: {data['average_rating']}/5")


def delete_book_ui(storage: BookStorage):
    """Интерфейс удаления книги"""
    books = storage.get_all_books()
    
    if not books:
        print("\n❌ Нет книг для удаления")
        return
    
    print("\n🗑 УДАЛЕНИЕ КНИГИ")
    print("-" * 30)
    print("Выберите способ удаления:")
    print("1. По номеру в списке")
    print("2. По автору и названию")
    print("0. Отмена")
    
    choice = input("\nВаш выбор (0-2): ").strip()
    
    if choice == "0":
        print("❌ Удаление отменено")
        return
    
    if choice == "1":
        # Удаление по номеру
        show_all_books_ui(storage)
        try:
            num = int(input("\nВведите номер книги для удаления: ").strip())
            success, title = storage.delete_book_by_index(num)
            if success:
                print(f"✅ Книга '{title}' успешно удалена!")
            else:
                print("❌ Неверный номер книги")
        except ValueError:
            print("❌ Пожалуйста, введите число")
    
    elif choice == "2":
        # Удаление по автору и названию
        author = input("Автор: ").strip()
        title = input("Название: ").strip()
        
        if not author or not title:
            print("❌ Автор и название не могут быть пустыми")
            return
        
        success, deleted_title = storage.delete_book_by_author_title(author, title)
        if success:
            print(f"✅ Книга '{deleted_title}' успешно удалена!")
        else:
            print("❌ Книга не найдена")
    
    else:
        print("❌ Неверный выбор")


def main():
    """Главная функция приложения"""
    storage = BookStorage()
    
    print("\n🎉 Добро пожаловать в Трекер прочитанных книг!")
    
    while True:
        print_menu()
        choice = input("\nВыберите действие (1-6): ").strip()
        
        if choice == '1':
            add_book_ui(storage)
        elif choice == '2':
            show_all_books_ui(storage)
        elif choice == '3':
            show_average_rating_ui(storage)
        elif choice == '4':
            show_author_stats_ui(storage)
        elif choice == '5':
            delete_book_ui(storage)
        elif choice == '6':
            print("\n👋 До свидания! Хорошего чтения!")
            break
        else:
            print("\n⚠️ Неверный выбор. Пожалуйста, выберите 1-6")
        
        input("\nНажмите Enter для продолжения...")


if __name__ == "__main__":
    main()