CREATE TABLE books(
    book_id SERIAL PRIMARY KEY,
    title TEXT,
    author VARCHAR(50),
    price NUMERIC(8,1),
    stock INTEGER CHECK (stock >= 0),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
ALTER TABLE books
ADD COLUMN updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP;

INSERT INTO books (title, author, price, stock)VALUES
('Преступление и наказание', 'Ф. Достоевский',299.3,5),
('Герой нашего времени','М. Лермонтов',399.5,4),
('Мёртвые души','Н. Гоголь',499.5,6),
('Пиковая дама','А. Пушкин',599.5,3);

SELECT * FROM books WHERE price > 200;

SELECT * FROM books WHERE stock > 0;

UPDATE books
SET price = 449.5, updated_at = NOW()
WHERE title = 'Пиковая дама';

DELETE FROM books WHERE stock = 0;


-- DROP TABLE books;