from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.category_orm import CategoryORM


class CategoryRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_all(self) -> list[CategoryORM]:
        return list(self.db.scalars(select(CategoryORM)).all())

    def get_by_id(self, category_id: str) -> CategoryORM | None:
        return self.db.get(CategoryORM, category_id)

    def create(self, name: str) -> CategoryORM:
        new_category = CategoryORM(name=name)
        self.db.add(new_category)
        self.db.commit()
        self.db.refresh(new_category)
        return new_category

    def update(self, category: CategoryORM, name: str) -> CategoryORM:
        category.name = name
        self.db.commit()
        self.db.refresh(category)
        return category

    def delete(self, category: CategoryORM) -> None:
        self.db.delete(category)
        self.db.commit()
