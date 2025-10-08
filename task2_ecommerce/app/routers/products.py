from fastapi import APIRouter, Depends
from typing import List
from ..models import Product
from ..database import AsyncSession, get_session
from ..auth import get_current_admin_user
from sqlmodel import select

router = APIRouter(prefix="/admin/products", tags=["products"])

@router.post("/", response_model=Product)
async def create_product(
    product: Product,
    session: AsyncSession = Depends(get_session),
    current_user: str = Depends(get_current_admin_user)
):
    session.add(product)
    await session.commit()
    await session.refresh(product)
    return product

@router.get("/../", response_model=List[Product])  # Public GET /products/
async def read_products(session: AsyncSession = Depends(get_session)):
    result = await session.exec(select(Product))
    return result.all()