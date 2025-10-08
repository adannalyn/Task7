from typing import Optional
from sqlmodel import SQLModel, Field

class Product(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    price: float
    stock: int

class CartItem(SQLModel, table=False):
    product_id: int
    quantity: int

class Order(SQLModel, table=False):
    user_id: str
    items: list
    total: float