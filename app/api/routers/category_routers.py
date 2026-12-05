from fastapi import APIRouter, Depends, HTTPException, status

# Импортируем функцию-зависимость
from app.api.dependencies import get_category_service
from app.schemas.category_schemas import Category, CategoryCreate, CategoryUpdate
from app.services.category_services import CategoryService

router = APIRouter(prefix="/categories", tags=["Категории"])


@router.get("")
def read_category(
    category_service: CategoryService = Depends(get_category_service),
) -> list[Category]:
    return category_service.list_categories()


@router.post("", status_code=status.HTTP_201_CREATED)
def create_category(
    payload: CategoryCreate,
    category_service: CategoryService = Depends(get_category_service),
) -> Category:
    return category_service.create_category(payload)


@router.patch("/{category_id}", status_code=status.HTTP_200_OK)
def update_category(
    category_id: str,
    payload: CategoryUpdate,
    service: CategoryService = Depends(get_category_service),
) -> Category:
    updated_category = service.update_category(category_id, payload)
    if updated_category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Category not found"
        )
    return updated_category


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(
    category_id: str, service: CategoryService = Depends(get_category_service)
):
    is_deleted = service.delete_category(category_id)
    if not is_deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Category not found"
        )
