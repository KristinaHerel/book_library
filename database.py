from sqlalchemy import create_engine, String, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session


engine = create_engine("sqlite:///library.db")


class Base(DeclarativeBase):
    pass


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    title: Mapped[str] = mapped_column(String, nullable=False)
    author: Mapped[str] = mapped_column(String, nullable=False)
    year: Mapped[int] = mapped_column(Integer, nullable=False)
    genre: Mapped[str] = mapped_column(String, nullable=False)


def init_db():
    Base.metadata.create_all(engine)


def get_books():
    with Session(engine) as session:
        return session.query(Book).all()


def get_book(book_id):
    with Session(engine) as session:
        return session.get(Book, book_id)


def add_book(title, author, year, genre):
    with Session(engine) as session:
        book = Book(
            title=title,
            author=author,
            year=year,
            genre=genre
        )

        session.add(book)
        session.commit()


def update_book(book_id, title, author, year, genre):
    with Session(engine) as session:
        book = session.get(Book, book_id)

        if book is not None:
            book.title = title
            book.author = author
            book.year = year
            book.genre = genre

            session.commit()


def delete_book(book_id):
    with Session(engine) as session:
        book = session.get(Book, book_id)

        if book is not None:
            session.delete(book)
            session.commit()