import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.product_model import Base


@pytest.fixture
def session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    with Session(engine) as db_session:
        yield db_session