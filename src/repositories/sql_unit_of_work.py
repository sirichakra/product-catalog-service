from sqlalchemy.orm import Session
from src.database import SessionLocal
from src.repositories.unit_of_work import IUnitOfWork
from src.repositories.product_repository import ProductRepository
from src.repositories.category_repository import CategoryRepository

class SQLUnitOfWork(IUnitOfWork):

    def __init__(self):
        self.session: Session = SessionLocal()
        self._products = ProductRepository(self.session)
        self._categories = CategoryRepository(self.session)

    @property
    def products(self) -> ProductRepository:
        return self._products

    @property
    def categories(self) -> CategoryRepository:
        return self._categories

    def begin(self):
        # SQLAlchemy session starts transaction automatically
        pass

    def commit(self):
        self.session.commit()

    def rollback(self):
        self.session.rollback()

    def dispose(self):
        self.session.close()
