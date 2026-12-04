import sqlite3
from pathlib import Path


def connect(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.executescript(Path(__file__).with_name('schema.sql').read_text(encoding='utf-8'))
    return db


def insert_loan(db, copy_id, reader_id, librarian_id, issued_on, due_on):
    with db:
        cursor = db.execute(
            'INSERT INTO loans(copy_id, reader_id, librarian_id, issued_on, due_on) '
            'VALUES (?, ?, ?, ?, ?)',
            (copy_id, reader_id, librarian_id, issued_on, due_on),
        )
    return cursor.lastrowid


def close_loan(db, loan_id, returned_on):
    with db:
        cursor = db.execute(
            'UPDATE loans SET returned_on=? WHERE id=? AND returned_on IS NULL',
            (returned_on, loan_id),
        )
    return cursor.rowcount
