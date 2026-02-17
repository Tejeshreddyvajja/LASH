from pydantic import BaseModel


class ProductCreate(BaseModel):
    title: str
    description: str
    price: float
    stock: int
