import pytest
from app.db.session import Session


@pytest.fixture
def session():
    db = Session()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def context():
    return {}