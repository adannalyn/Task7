from fastapi import APIRouter, Depends, HTTPException
import json
from datetime import datetime
from ..models import CartItem, Order
from ..database import get_session
from ..auth import get_current_user
from ..routers.products import read_products  # Reuse

router = APIRouter(prefix="/cart", tags=["cart"])

carts = {}  # In-memory carts

@router.post("/add/")
async def add_to_cart(
    item: CartItem,
    current_user: str = Depends(get_current_user)
):
    if current_user not in carts:
        carts[current_user] = []
    carts[current_user].append(item)
    return {"message": "Added to cart"}

@router.post("/checkout/")
async def checkout(
    current_user: str = Depends(get_current_user)
):
    if current_user not in carts or not carts[current_user]:
        raise HTTPException(status_code=400, detail="Cart empty")
    # Calculate total (simplified, assume products fetched)
    total = 100.0  # Placeholder
    order = Order(user_id=current_user, items=carts[current_user], total=total)
    # Save to json
    try:
        with open("orders.json", "r") as f:
            orders = json.load(f)
    except FileNotFoundError:
        orders = []
    orders.append(order.dict())
    with open("orders.json", "w") as f:
        json.dump(orders, f)
    carts[current_user] = []
    return {"order_id": len(orders), "total": total}