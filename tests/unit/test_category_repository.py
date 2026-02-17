import uuid
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.database import Base
from src.models.category import Category
from src.repositories.category_repository import CategoryRepository

engine = create_engine("sqlite:///:memory:")
SessionLocal = sessionmaker(bind=engine)

def setup_module():
    Base.metadata.create_all(bind=engine)

def test_add_and_get_category():
    session = SessionLocal()
    repo = CategoryRepository(session)

    category = Category(
        id=uuid.uuid4(),
        name="Electronics",
        description="Electronic items"
    )

    repo.add(category)
    session.commit()

    fetched = repo.get_by_id(category.id)
    assert fetched is not None
    assert fetched.name == "Electronics"

    session.close()
