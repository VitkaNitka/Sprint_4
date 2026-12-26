import pytest
from main import BooksCollector

class TestBooksCollector:
    def test_add_new_book_book_has_no_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Проект "Аве Мария"')
        assert collector.get_book_genre('Проект "Аве Мария"') == ''

    @pytest.mark.parametrize('book_name', ['Проект "Аве Мария"', 'Марсианин'])
    def test_add_new_book_adds_books(self, book_name):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        assert book_name in collector.get_books_genre()

    @pytest.mark.parametrize('book_name', ['', 'Над пропастью во ржи ржи ржи ржи ржи ржии'])
    def test_add_new_book_with_empty_or_41symbols_name_is_not_added(self, book_name):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        assert book_name not in collector.get_books_genre()

    def test_set_book_genre_sets_genre_for_existing_book(self):
        collector = BooksCollector()
        collector.add_new_book('Проект "Аве Мария"')
        collector.set_book_genre('Проект "Аве Мария"', 'Фантастика')
        assert collector.get_book_genre('Проект "Аве Мария"') == 'Фантастика'

    def test_set_book_genre_non_existing_genre_does_not_set(self):
        collector = BooksCollector()
        collector.add_new_book('Проект "Аве Мария"')
        collector.set_book_genre('Проект "Аве Мария"', 'Крутая книга!')
        assert collector.get_book_genre('Проект "Аве Мария"') == ''
    
    def test_set_book_genre_for_non_existing_book_genre_does_not_set(self):
        collector = BooksCollector()
        collector.set_book_genre('Десять негритят', 'Детективы')
        assert collector.get_book_genre('Десять негритят') is None

    def test_get_book_genre_returns_genre_by_book_name(self):
        collector = BooksCollector()
        collector.add_new_book('Марсианин')
        collector.set_book_genre('Марсианин', 'Фантастика')
        assert collector.get_book_genre('Марсианин') == 'Фантастика'

    def test_get_books_with_specific_genre_returns_books_of_that_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Проект "Аве Мария"')
        collector.add_new_book('Марсианин')
        collector.add_new_book('1408')
        collector.set_book_genre('Проект "Аве Мария"', 'Фантастика')
        collector.set_book_genre('Марсианин', 'Фантастика')
        collector.set_book_genre('1408', 'Ужасы')
        assert collector.get_books_with_specific_genre('Фантастика') == ['Проект "Аве Мария"', 'Марсианин']
    
    def test_get_books_with_specific_genre_for_non_existing_genre_returns_empty_list(self):
        collector = BooksCollector()
        assert collector.get_books_with_specific_genre('Фанфик') == []

    def test_get_books_genre_when_dictionary_is_empty_returns_empty_dictionary(self):
        collector = BooksCollector()
        assert collector.get_books_genre() == {}

    def test_get_books_genre_when_dictionary_is_not_empty_returns_dictionary_contents(self):
        collector = BooksCollector()
        collector.add_new_book('Проект "Аве Мария"')
        collector.add_new_book('1408')
        collector.set_book_genre('1408', 'Ужасы')
        assert collector.get_books_genre() == {
            'Проект "Аве Мария"': '',
            '1408': 'Ужасы'
            }

    def test_get_books_for_children_returns_non_age_rating_books(self):
        collector = BooksCollector()
        collector.add_new_book('Проект "Аве Мария"')
        collector.add_new_book('Марсианин')
        collector.add_new_book('1408')
        collector.set_book_genre('Проект "Аве Мария"', 'Фантастика')
        collector.set_book_genre('Марсианин', 'Фантастика')
        collector.set_book_genre('1408', 'Ужасы')
        assert collector.get_books_for_children() == ['Проект "Аве Мария"', 'Марсианин']

    def test_get_books_for_children_does_not_return_books_without_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Проект "Аве Мария"')
        collector.add_new_book('1408')
        collector.set_book_genre('Проект "Аве Мария"', 'Фантастика')
        assert collector.get_books_for_children() == ['Проект "Аве Мария"']

    def test_add_book_in_favorites_adds_book_to_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Проект "Аве Мария"')
        collector.add_book_in_favorites('Проект "Аве Мария"')
        assert 'Проект "Аве Мария"' in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_does_not_add_non_existing_book(self):
        collector = BooksCollector()
        collector.add_book_in_favorites('Проект "Аве Мария"')
        assert 'Проект "Аве Мария"' not in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_does_not_add_one_book_to_favorites_twice(self):
        collector = BooksCollector()
        collector.add_new_book('Проект "Аве Мария"')
        collector.add_book_in_favorites('Проект "Аве Мария"')
        collector.add_book_in_favorites('Проект "Аве Мария"')
        assert collector.get_list_of_favorites_books() == ['Проект "Аве Мария"']

    def test_delete_book_from_favorites_deletes_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Марсианин')
        collector.add_book_in_favorites('Марсианин')
        collector.delete_book_from_favorites('Марсианин')
        assert collector.get_list_of_favorites_books() == []

    def test_delete_book_from_favorites_does_not_affect_favorites_list_when_book_is_not_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Проект "Аве Мария"')
        collector.add_book_in_favorites('Проект "Аве Мария"')
        collector.delete_book_from_favorites('Марсианин')
        assert collector.get_list_of_favorites_books() == ['Проект "Аве Мария"']

    def test_get_list_of_favorites_books_returns_list_of_favorites_books(self):
        collector = BooksCollector()
        collector.add_new_book('Десять негритят')
        collector.add_new_book('Хоббит, или Туда и обратно')
        collector.add_book_in_favorites('Десять негритят')
        collector.add_book_in_favorites('Хоббит, или Туда и обратно')
        assert collector.get_list_of_favorites_books() == ['Десять негритят', 'Хоббит, или Туда и обратно']

    def test_get_list_of_favorites_books_returns_empty_list_when_no_favorites(self):
        collector = BooksCollector()
        assert collector.get_list_of_favorites_books() == []
