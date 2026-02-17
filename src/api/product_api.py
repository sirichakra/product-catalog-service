from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from src.api.schemas import ProductCreate, ProductResponse
from src.models.product import Product
from src.services.product_service import ProductService
from src.api.dependencies import get_uow

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(data: ProductCreate, uow=Depends(get_uow)):
    product = Product(**data.model_dump())
    service = ProductService(uow)
    return service.create_product(product)

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: str, uow=Depends(get_uow)):
    service = ProductService(uow)
    product = service.get_product(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.get("/", response_model=List[ProductResponse])
def list_products(skip: int = 0, limit: int = 10, uow=Depends(get_uow)):
    service = ProductService(uow)
    return service.get_all_products(skip, limit)

@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: str, data: ProductCreate, uow=Depends(get_uow)):
    service = ProductService(uow)
    product = Product(**data.model_dump())
    updated = service.update_product(product_id, product)
    if not updated:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: str, uow=Depends(get_uow)):
    service = ProductService(uow)
    if not service.delete_product(product_id):
        raise HTTPException(status_code=404, detail="Product not found")

@router.get("/search", response_model=List[ProductResponse])
def search_products(
    q: str = None,
    category_id: str = None,
    min_price: float = None,
    max_price: float = None,
    skip: int = 0,
    limit: int = 10,
    uow=Depends(get_uow)
):
    service = ProductService(uow)
    return service.search_products(
        keyword=q,
        category_id=category_id,
        min_price=min_price,
        max_price=max_price,
        skip=skip,
        limit=limit
    )
