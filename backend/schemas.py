from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class UserCreate(BaseModel):
    username: str
    password: str
    role: str # 'merchant' or 'customer'

class UserResponse(BaseModel):
    id: UUID
    username: str
    role: str
    created_at: datetime

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class ProductBase(BaseModel):
    title: str
    description: Optional[str] = None
    price: float
    image_url: Optional[str] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    title: Optional[str] = None
    price: Optional[float] = None

class ProductResponse(ProductBase):
    id: UUID
    merchant_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True

class OrderCreate(BaseModel):
    product_id: UUID

class OrderResponse(BaseModel):
    id: UUID
    customer_id: UUID
    product_id: UUID
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
