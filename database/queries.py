table_books= """ CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    name TEXT ,
    author TEXT,
    book_id INTEGER NOT NULL
) """

insert_book = 'INSERT INTO books (name, author, book_id) VALUES (?, ?, ?)'


table_books_detail= """ CREATE TABLE IF NOT EXISTS books_detail (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    genre TEXT, 
    book_id INTEGER NOT NULL
) """


insert_book_detail = 'INSERT INTO books_detail (genre, book_id) VALUES (?, ?)'


get_books = """
SELECT b.book_id, name, author, genre
FROM books b
INNER JOIN books_detail bd ON b.book_id = bd.book_id;
"""