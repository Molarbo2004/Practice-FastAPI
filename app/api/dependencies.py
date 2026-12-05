from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.services.book_services import BookService
from app.services.category_services import CategoryService


def get_book_service(db: Session = Depends(get_db)) -> BookService:
    """Функция для извлечения зависимости BookService"""
    return BookService(db)


def get_category_service(db: Session = Depends(get_db)) -> CategoryService:
    """Функция для извлечения зависимости Category"""
    return CategoryService(db)
