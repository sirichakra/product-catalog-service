from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from src.api.schemas import CategoryCreate, CategoryResponse
from src.models.category import Category
from src.services.category_service import CategoryService
from src.api.dependencies import get_uow

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_category(data: CategoryCreate, uow=Depends(get_uow)):
    category = Category(**data.model_dump())
    service = CategoryService(uow)
    return service.create_category(category)

@router.get("/{category_id}", response_model=CategoryResponse)
def get_category(category_id: str, uow=Depends(get_uow)):
    service = CategoryService(uow)
    category = service.get_category(category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@router.get("/", response_model=List[CategoryResponse])
def list_categories(skip: int = 0, limit: int = 10, uow=Depends(get_uow)):
    service = CategoryService(uow)
    return service.get_all_categories(skip, limit)

@router.put("/{category_id}", response_model=CategoryResponse)
def update_category(category_id: str, data: CategoryCreate, uow=Depends(get_uow)):
    service = CategoryService(uow)
    category = Category(**data.model_dump())
    updated = service.update_category(category_id, category)
    if not updated:
        raise HTTPException(status_code=404, detail="Category not found")
    return updated

@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: str, uow=Depends(get_uow)):
    service = CategoryService(uow)
    if not service.delete_category(category_id):
        raise HTTPException(status_code=404, detail="Category not found")
