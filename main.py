from fastapi import FastAPI, status, HTTPException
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

# Категории 
class Category(BaseModel):
    id: str
    name: str

class CategoryCreate(BaseModel):
    name: str

class CategoryUpdate(BaseModel):
    name: str


categories: list[Category] = []

# Получить список категорий 
@app.get("/categories", status_code=status.HTTP_200_OK)
def get_categories() -> list[Category]:
    return categories


# Добавить категорию
@app.post("/categories", status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreate) -> Category:
    new_category = Category(id = str(uuid4()), name = payload.name)
    categories.append(new_category)
    return new_category


# Обновить категорию
@app.patch("/categories/{category_id}", status_code = status.HTTP_200_OK)
def categoriy_update(category_id: str, payload: CategoryUpdate):
    for category in categories:
       if category.id == category_id:
           category.name = payload.name
           return category
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Category not found"
    )

# Удалить категорию 
@app.delete("/categories/{category_id}", status_code = status.HTTP_204_NO_CONTENT)
def category_delete(category_id: str):
    for category in categories:
        if category.id == category_id:
            categories.remove(category)
            return 
    raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )
