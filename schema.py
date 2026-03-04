from pydantic import BaseModel, ConfigDict


class BookBase(BaseModel):
    name: str
    description: str | None = None
    price: int


class BookCreate(BookBase):
    pass


class BookUpdate(BookBase):
    pass


class BookOut(BookBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
