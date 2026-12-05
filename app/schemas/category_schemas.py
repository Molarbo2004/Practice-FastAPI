from pydantic import BaseModel, ConfigDict


# Категории
class Category(BaseModel):
    id: str
    name: str
    model_config = ConfigDict(from_attributes=True)


class CategoryCreate(BaseModel):
    name: str


class CategoryUpdate(BaseModel):
    name: str
