from pydantic import BaseModel
from typing import Optional
from uuid import UUID

# -------- CATEGORY --------

class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryResponse(CategoryCreate):
    id: UUID

    class Config:
        from_attributes = True


# -------- PRODUCT --------

class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    sku: str

class ProductResponse(ProductCreate):
    id: UUID

    class Config:
        from_attributes = True
