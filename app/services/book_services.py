from sqlalchemy.orm import Session

from app.repositories.book_repository import BookRepository
from app.schemas.book_schemas import AddBookSchema, BookSchema


class BookService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.book_repository = BookRepository(db)

    def add_books(self, book_create: AddBookSchema) -> BookSchema:
        book_orm = self.book_repository.post_book(
            title=book_create.title, author=book_create.author
        )
        return BookSchema.model_validate(book_orm)

    def get_book(self) -> BookSchema | None:
        book_orm = self.book_repository.get_book()
        if book_orm is None:
            return None
        return BookSchema.model_validate(book_orm)
