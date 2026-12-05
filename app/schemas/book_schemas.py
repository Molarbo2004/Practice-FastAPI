from pydantic import BaseModel, ConfigDict


class BookSchema(BaseModel):
    id: str
    title: str
    author: str
    model_config = ConfigDict(from_attributes=True)


class AddBookSchema(BaseModel):
    title: str
    author: str
