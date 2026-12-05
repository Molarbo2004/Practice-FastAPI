from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.books_orm import BookORM


class BookRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_book(self) -> BookORM | None:
        return self.db.scalar(select(BookORM))

    def post_book(self, title: str, author: str) -> BookORM:
        new_book = BookORM(title=title, author=author)
        self.db.add(new_book)
        self.db.commit()
        self.db.refresh(new_book)
        return new_book
