from fastapi import APIRouter, Depends, HTTPException, status

# Импортируем функцию-зависимость
from app.api.dependencies import get_book_service
from app.schemas.book_schemas import AddBookSchema, BookSchema
from app.services.book_services import BookService

router = APIRouter(prefix="/books", tags=["Книги"])


@router.get("/", response_model=BookSchema, status_code=status.HTTP_200_OK)
def get_book(service: BookService = Depends(get_book_service)):
    """Получить любимую книгу"""
    book = service.get_book()

    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Нету пока любимой книги"
        )
    return book


@router.post("/", response_model=BookSchema, status_code=status.HTTP_201_CREATED)
def add_book(payload: AddBookSchema, service: BookService = Depends(get_book_service)):
    """Добавить новую книгу"""
    new_book = service.add_books(payload)
    return new_book
