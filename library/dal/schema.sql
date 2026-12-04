PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS publishers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS authors (
    id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY,
    isbn TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    publication_year INTEGER NOT NULL CHECK (publication_year BETWEEN 1 AND 9999),
    publisher_id INTEGER NOT NULL REFERENCES publishers(id),
    category_id INTEGER NOT NULL REFERENCES categories(id)
);
CREATE TABLE IF NOT EXISTS book_authors (
    book_id INTEGER NOT NULL REFERENCES books(id),
    author_id INTEGER NOT NULL REFERENCES authors(id),
    PRIMARY KEY (book_id, author_id)
);
CREATE TABLE IF NOT EXISTS copies (
    id INTEGER PRIMARY KEY,
    book_id INTEGER NOT NULL REFERENCES books(id),
    inventory_number TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS readers (
    id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    card_number TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS librarians (
    id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS loans (
    id INTEGER PRIMARY KEY,
    copy_id INTEGER NOT NULL REFERENCES copies(id),
    reader_id INTEGER NOT NULL REFERENCES readers(id),
    librarian_id INTEGER NOT NULL REFERENCES librarians(id),
    issued_on TEXT NOT NULL,
    due_on TEXT NOT NULL CHECK (due_on >= issued_on),
    returned_on TEXT CHECK (returned_on IS NULL OR returned_on >= issued_on)
);
CREATE UNIQUE INDEX IF NOT EXISTS one_active_loan_per_copy
    ON loans(copy_id) WHERE returned_on IS NULL;
