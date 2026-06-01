from models import Book, Library


def menu():
    print("\n📚 МЕНЮ БИБЛИОТЕКА")
    print("1. Добави книга")
    print("2. Покажи всички книги")
    print("3. Търси книга")
    print("4. Заеми книга")
    print("5. Върни книга")
    print("6. Изтрий книга")
    print("7. Показване на заети книги")
    print("0. Изход")


def main():
    library = Library("Моята библиотека")

    library.add_book(Book("Под игото", "Иван Вазов", 1894))
    library.add_book(Book("1984", "Джордж Оруел", 1949))
    library.add_book(Book("Хари Потър", "Дж. К. Роулинг", 1997))

    while True:
        menu()
        choice = input("Избери опция: ")

        if choice == "1":
            title = input("Заглавие: ")
            author = input("Автор: ")
            year = input("Година: ")
            print(library.add_book(Book(title, author, year)))

        elif choice == "2":
            print(library.list_books())

        elif choice == "3":
            keyword = input("Търсене: ")
            print(library.find_book(keyword))

        elif choice == "4":
            title = input("Книга за заемане: ")
            for book in library.books:
                if book.title.lower() == title.lower():
                    print(book.borrow())
                    break
            else:
                print("Няма такава книга.")

        elif choice == "5":
            title = input("Книга за връщане: ")
            for book in library.books:
                if book.title.lower() == title.lower():
                    print(book.return_book())
                    break
            else:
                print("Няма такава книга.")

        elif choice == "6":
            title = input("Изтрий книга: ")
            print(library.remove_book(title))

        elif choice == "7":
            print(library.borrowed_books())

        elif choice == "0":
            print("Изход...")
            break

        else:
            print("Невалиден избор!")


if __name__ == "__main__":
    main()