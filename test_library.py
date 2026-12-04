import sqlite3
import unittest

from library.dal.database import connect
from library.bll.loans import issue_book, return_book


class LibraryTest(unittest.TestCase):
    def setUp(self):
        self.db = connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.executescript("""
            INSERT INTO publishers VALUES (1, 'Учебное издательство');
            INSERT INTO categories VALUES (1, 'Программирование');
            INSERT INTO authors VALUES (1, 'Учебный автор');
            INSERT INTO books VALUES (1, '9780000000001', 'Учебная книга', 2026, 1, 1);
            INSERT INTO book_authors VALUES (1, 1);
            INSERT INTO copies VALUES (1, 1, 'INV-001');
            INSERT INTO readers VALUES (1, 'Демонстрационный читатель', 'R-001');
            INSERT INTO librarians VALUES (1, 'Демонстрационный библиотекарь');
        """)

    def test_issue_creates_active_loan(self):
        loan_id = issue_book(self.db, 1, 1, 1, '2026-12-04', '2026-12-18')
        row = self.db.execute('SELECT copy_id, returned_on FROM loans WHERE id=?', (loan_id,)).fetchone()
        self.assertEqual(tuple(row), (1, None))

    def test_copy_cannot_be_issued_twice(self):
        issue_book(self.db, 1, 1, 1, '2026-12-04', '2026-12-18')
        with self.assertRaises(ValueError):
            issue_book(self.db, 1, 1, 1, '2026-12-05', '2026-12-19')
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM loans').fetchone()[0], 1)

    def test_return_allows_new_loan(self):
        first = issue_book(self.db, 1, 1, 1, '2026-12-04', '2026-12-18')
        return_book(self.db, first, '2026-12-05')
        second = issue_book(self.db, 1, 1, 1, '2026-12-06', '2026-12-20')
        self.assertNotEqual(first, second)

    def test_due_date_before_issue_is_rejected(self):
        with self.assertRaises(ValueError):
            issue_book(self.db, 1, 1, 1, '2026-12-04', '2026-12-03')

    def test_unknown_reader_is_rejected_by_foreign_key(self):
        with self.assertRaises(sqlite3.IntegrityError):
            issue_book(self.db, 1, 999, 1, '2026-12-04', '2026-12-18')


if __name__ == '__main__':
    unittest.main()
