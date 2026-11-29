from fastapi import FastAPI, status, HTTPException, Depends
from pydantic import BaseModel
from uuid import uuid4
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column, Session
from contextlib import asynccontextmanager


DATABASE_URL = "postgresql+psycopg://postgres:admin@127.0.0.1:5432/postgres"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

def get_db():
    """Функция для создания сессий с БД"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Базовый класс для всех моделей таблиц БД
class Base(DeclarativeBase):
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))

# Таблица *Книги*
class BookORM(Base):
    __tablename__ = "Books"
    title: Mapped[str]
    author: Mapped[str]


class BookSchema(BaseModel):
    id: str
    title: str
    author: str
    
class AddBookSchema(BaseModel):
    title: str 
    author: str


def book_to_model(book_item: BookORM) -> BookSchema:
    """Конвертация объекта ORM в Pydantic"""
    return BookSchema(id=book_item.id, title=book_item.title, author=book_item.author)

@app.get("/")
def check_health(db: Session = Depends(get_db)):
    return {"Health Check": True}

# Эндпоинт получения книги 
@app.get("/book")
def get_book(db: Session = Depends(get_db)) -> str:
    book_from_db = db.scalar(select(BookORM))
    
    if book_from_db is None:
        return "Нету пока любимой книги"
        
    return f"Любимая книга: {book_from_db.title}. Ее автор: {book_from_db.author}"

@app.post("/add_book")
def add_book(payload: AddBookSchema, db: Session = Depends(get_db)) -> BookSchema:
    new_book = BookORM(title=payload.title, author=payload.author)
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    
    return book_to_model(new_book)


# Категории 
class Category(BaseModel):
    id: str
    name: str

class CategoryCreate(BaseModel):
    name: str

class CategoryUpdate(BaseModel):
    name: str

# Таблица категорий
class CategoryORM(Base):
    __tablename__ = "categories"
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))
    name: Mapped[str]

def categories_to_model(categories_item: CategoryORM) -> Category:
    return Category(id = categories_item.id, name=categories_item.name)

# Получить список категорий 
@app.get("/categories", status_code=status.HTTP_200_OK)
def get_categories(db: Session = Depends(get_db)) -> list[Category]:
    categories_spisok = db.scalars(select(CategoryORM)).all()
    return [categories_to_model(categories) for categories in categories_spisok]

# Добавить категорию
@app.post("/categories", status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreate, db: Session = Depends(get_db)) -> Category:
    new_category = CategoryORM(name=payload.name)
    db.add(new_category)
    db.commit()
    return categories_to_model(new_category)

@app.patch("/categories/{category_id}", status_code=status.HTTP_200_OK)
def category_update(category_id: str, payload: CategoryUpdate, db: Session = Depends(get_db)) -> Category:
    category_db = db.get(CategoryORM, category_id)
    
    if category_db is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )
    
    if payload.name:
        category_db.name = payload.name
        
    db.commit()
    return categories_to_model(category_db)
    

# Удалить категорию 
@app.delete("/categories/{category_id}", status_code = status.HTTP_204_NO_CONTENT)
def category_delete(category_id: str, db: Session = Depends(get_db)):
    category_to_delete = db.get(CategoryORM, category_id)
    if category_to_delete is None:
        raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Category not found"
                )
        
    db.delete(category_to_delete)
    db.commit()
    
