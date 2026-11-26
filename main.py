from fastapi import FastAPI
from pydantic import BaseModel
from uuid import uuid4

class BookSchema(BaseModel):
    id: str
    title: str
    author: str
    
class AddBookSchema(BaseModel):
    title: str
    author: str


book: str | None = None

app = FastAPI()


@app.get("/")
def check_health():
    return {"Health Check": True}

@app.get("/book")
def get_books() -> str:
    if book is None:
        return "Нету пока любимой книги"
    return f"Любимая книга: {book.title}. Ее автор: {book.author}"

@app.post("/add_book")
def add_book(payload: AddBookSchema) -> BookSchema:
    global book
    book = BookSchema(id=str(uuid4()),title=payload.title, author=payload.author)
    return book




