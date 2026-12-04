import sqlite3
from datetime import date

from library.dal.database import close_loan, insert_loan


def issue_book(db, copy_id, reader_id, librarian_id, issued_on, due_on):
    if date.fromisoformat(due_on) < date.fromisoformat(issued_on):
        raise ValueError('Срок возврата не может быть раньше даты выдачи')
    try:
        return insert_loan(db, copy_id, reader_id, librarian_id, issued_on, due_on)
    except sqlite3.IntegrityError as error:
        if error.sqlite_errorname == 'SQLITE_CONSTRAINT_UNIQUE':
            raise ValueError('Экземпляр уже выдан') from error
        raise


def return_book(db, loan_id, returned_on):
    date.fromisoformat(returned_on)
    try:
        updated = close_loan(db, loan_id, returned_on)
    except sqlite3.IntegrityError as error:
        raise ValueError('Возврат не может быть раньше выдачи') from error
    if not updated:
        raise ValueError('Активная выдача не найдена')
