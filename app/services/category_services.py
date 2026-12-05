from sqlalchemy.orm import Session

from app.repositories.category_repository import CategoryRepository
from app.schemas.category_schemas import Category, CategoryCreate, CategoryUpdate


class CategoryService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.category_repository = CategoryRepository(db)

    def list_categories(self) -> list[Category]:
        categories = self.category_repository.get_all()
        return [Category.model_validate(c) for c in categories]

    def create_category(self, category_create: CategoryCreate) -> Category:
        category = self.category_repository.create(name=category_create.name)
        return Category.model_validate(category)

    def update_category(
        self, category_id: str, payload: CategoryUpdate
    ) -> Category | None:
        category_orm = self.category_repository.get_by_id(category_id)

        if category_orm is None:
            return None

        if payload.name:
            category_orm.name = payload.name

        updated_category = self.category_repository.update(
            category_orm, name=payload.name
        )
        return Category.model_validate(updated_category)

    def delete_category(self, category_id: str) -> bool:
        category_orm = self.category_repository.get_by_id(category_id)
        if category_orm is None:
            return False

        self.category_repository.delete(category_orm)
        return True
