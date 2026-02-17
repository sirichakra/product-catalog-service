import uuid
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.database import Base
from src.models.product import Product
from src.repositories.product_repository import ProductRepository

# Use SQLite for unit testing
engine = create_engine("sqlite:///:memory:")
SessionLocal = sessionmaker(bind=engine)

def setup_module():
    Base.metadata.create_all(bind=engine)

def test_add_and_get_product():
    session = SessionLocal()
    repo = ProductRepository(session)

    product = Product(
        id=uuid.uuid4(),
        name="Test Product",
        description="Test Desc",
        price=100.0,
        sku="TESTSKU123"
    )

    repo.add(product)
    session.commit()

    fetched = repo.get_by_id(product.id)
    assert fetched is not None
    assert fetched.name == "Test Product"

    session.close()
