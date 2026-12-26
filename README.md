# Sprint_4
Добавлено тестовое покрытие для класса BooksCollector, отвечающего за работу со списком книг и избранным:

1. `test_add_new_book_book_has_no_genre` — добавление книги без жанра;
2. `test_add_new_book_adds_books`* — добавление книг с разными названиями *(*тест с параметризацией)*;
3. `test_add_new_book_with_empty_or_41symbols_name_is_not_added`* — книга с пустым назвавнием, названием > 40 символов не добавляется в список *(*тест с параметризацией)*;
4. `test_set_book_genre_sets_genre_for_existing_book` — присвоение существующей книге допустимого жанра;
5. `test_set_book_genre_non_existing_genre_does_not_set` — книге нельзя присвоить недопустимый жанр;
6. `test_set_book_genre_for_non_existing_book_genre_does_not_set` — жанр не присваивается, если книги нет в коллекции;
7. `test_get_book_genre_returns_genre_by_book_name` — по имени существующей книги можно получить её жанр;
8. `test_get_books_with_specific_genre_returns_books_of_that_genre` — получение списка книг с указанным и допустимым жанром;
9. `test_get_books_with_specific_genre_for_non_existing_genre_returns_empty_list` — при указании несуществующего жанра выводится пустой список;
10. `test_get_books_genre_when_dictionary_is_empty_returns_empty_dictionary` — проверяет, что метод возвращает пустой словарь `{}`, если в коллекции нет книг;
11. `test_get_books_genre_when_dictionary_is_not_empty_returns_dictionary_contents` — проверяет, что метод возвращает словарь со всеми добавленными книгами и присвоенными им жанрами;
12. `test_get_books_for_children_returns_non_age_rating_books` — выводит список книг без возрастных ограничений;
13. `test_get_books_for_children_does_not_return_books_without_genre` — в список книг для детей не попадают книги, у которых не указан жанр;
14. `test_add_book_in_favorites_adds_book_to_favorites` — существующая книга добавляется в избранное;
15. `test_add_book_in_favorites_does_not_add_non_existing_book` — несуществующая книга не добавляется в избранное;
16. `test_add_book_in_favorites_does_not_add_one_book_to_favorites_twice` — книга добавляется в избранное только один раз;
17. `test_delete_book_from_favorites_deletes_book_from_favorites` — успешное удаление книги из избранного;
18. `test_delete_book_from_favorites_does_not_affect_favorites_list_when_book_is_not_in_favorites` — попытка удалить из списка избранного отсутствующую в избранном книгу;
19. `test_get_list_of_favorites_books_returns_list_of_favorites_books` — проверяет, что метод возвращает список всех добавленных в избранное книг;
20. `test_get_list_of_favorites_books_returns_empty_list_when_no_favorites` — проверяет, что метод возвращает пустой список, если в избранном нет книг;