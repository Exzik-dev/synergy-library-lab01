from contextlib import closing

from library.bll.loans import issue_book, return_book
from library.dal.database import connect


def main():
    with closing(connect(':memory:')) as db:
        db.executescript("""
            INSERT INTO publishers VALUES (1, 'Учебное издательство');
            INSERT INTO categories VALUES (1, 'Программирование');
            INSERT INTO authors VALUES (1, 'Учебный автор');
            INSERT INTO books VALUES (1, '9780000000001', 'Учебная книга', 2026, 1, 1);
            INSERT INTO book_authors VALUES (1, 1);
            INSERT INTO copies VALUES (1, 1, 'INV-001');
            INSERT INTO readers VALUES (1, 'Демонстрационный читатель', 'R-001');
            INSERT INTO librarians VALUES (1, 'Демонстрационный библиотекарь');
        """)
        loan_id = issue_book(db, 1, 1, 1, '2026-12-04', '2026-12-18')
        print(f'Выдача №{loan_id}: экземпляр INV-001 выдан до 18.12.2026')
        try:
            issue_book(db, 1, 1, 1, '2026-12-05', '2026-12-19')
        except ValueError as error:
            print(f'Повторная выдача отклонена: {error}')
        return_book(db, loan_id, '2026-12-05')
        print('Возврат зарегистрирован. Экземпляр снова доступен.')


if __name__ == '__main__':
    main()
