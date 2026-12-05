from sqlalchemy.orm import Mapped

from .base import Base


# Таблица категорий
class CategoryORM(Base):
    __tablename__ = "categories"
    name: Mapped[str]
