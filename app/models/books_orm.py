from sqlalchemy.orm import Mapped

from .base import Base


# Таблица *Книги*
class BookORM(Base):
    __tablename__ = "books"
    title: Mapped[str]
    author: Mapped[str]
