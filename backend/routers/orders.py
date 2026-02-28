from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import models, schemas, dependencies
from database import get_db

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=schemas.OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(
    order: schemas.OrderCreate, 
    db: Session = Depends(get_db), 
    current_customer: models.User = Depends(dependencies.get_current_customer)
):
    product = db.query(models.Product).filter(models.Product.id == order.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    new_order = models.Order(
        customer_id=current_customer.id, 
        product_id=product.id,
        status="completed"
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order

@router.get("/", response_model=List[schemas.OrderResponse])
def get_customer_orders(
    db: Session = Depends(get_db), 
    current_customer: models.User = Depends(dependencies.get_current_customer)
):
    # Depending on requirements, we can let customer view their own orders
    orders = db.query(models.Order).filter(models.Order.customer_id == current_customer.id).all()
    return orders
