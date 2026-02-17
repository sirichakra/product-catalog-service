from typing import List, Optional
from src.models.category import Category
from src.repositories.unit_of_work import IUnitOfWork

class CategoryService:

    def __init__(self, uow: IUnitOfWork):
        self.uow = uow

    def create_category(self, category: Category) -> Category:
        try:
            self.uow.begin()
            self.uow.categories.add(category)
            self.uow.commit()
            return category
        except Exception:
            self.uow.rollback()
            raise
        finally:
            self.uow.dispose()

    def get_category(self, category_id: str) -> Optional[Category]:
        try:
            return self.uow.categories.get_by_id(category_id)
        finally:
            self.uow.dispose()

    def get_all_categories(self, skip: int = 0, limit: int = 100) -> List[Category]:
        try:
            return self.uow.categories.get_all(skip, limit)
        finally:
            self.uow.dispose()

    def update_category(self, category_id: str, category: Category) -> Optional[Category]:
        try:
            self.uow.begin()
            updated = self.uow.categories.update(category_id, category)
            if not updated:
                return None
            self.uow.commit()
            return updated
        except Exception:
            self.uow.rollback()
            raise
        finally:
            self.uow.dispose()

    def delete_category(self, category_id: str) -> bool:
        try:
            self.uow.begin()
            result = self.uow.categories.delete(category_id)
            if not result:
                return False
            self.uow.commit()
            return True
        except Exception:
            self.uow.rollback()
            raise
        finally:
            self.uow.dispose()
