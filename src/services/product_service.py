from typing import List, Optional
from src.models.product import Product
from src.repositories.unit_of_work import IUnitOfWork

class ProductService:

    def __init__(self, uow: IUnitOfWork):
        self.uow = uow

    def create_product(self, product: Product) -> Product:
        try:
            self.uow.begin()
            self.uow.products.add(product)
            self.uow.commit()
            return product
        except Exception:
            self.uow.rollback()
            raise
        finally:
            self.uow.dispose()

    def get_product(self, product_id: str) -> Optional[Product]:
        try:
            return self.uow.products.get_by_id(product_id)
        finally:
            self.uow.dispose()

    def get_all_products(self, skip: int = 0, limit: int = 10) -> List[Product]:
        try:
            return self.uow.products.get_all(skip, limit)
        finally:
            self.uow.dispose()

    def update_product(self, product_id: str, product: Product) -> Optional[Product]:
        try:
            self.uow.begin()
            updated = self.uow.products.update(product_id, product)
            if not updated:
                return None
            self.uow.commit()
            return updated
        except Exception:
            self.uow.rollback()
            raise
        finally:
            self.uow.dispose()

    def delete_product(self, product_id: str) -> bool:
        try:
            self.uow.begin()
            result = self.uow.products.delete(product_id)
            if not result:
                return False
            self.uow.commit()
            return True
        except Exception:
            self.uow.rollback()
            raise
        finally:
            self.uow.dispose()

    def search_products(
        self,
        keyword: str = None,
        category_id: str = None,
        min_price: float = None,
        max_price: float = None,
        skip: int = 0,
        limit: int = 10
    ):
        try:
            return self.uow.products.search(
                keyword=keyword,
                category_id=category_id,
                min_price=min_price,
                max_price=max_price,
                skip=skip,
                limit=limit
            )
        finally:
            self.uow.dispose()
