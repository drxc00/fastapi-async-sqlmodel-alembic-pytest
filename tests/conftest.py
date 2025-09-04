import pytest
from app.main import app as main_app
from app.core.database import DBConfig, DatabaseHandler, db
from app.core.config import test_database_config
from contextlib import ExitStack
from fastapi.testclient import TestClient
import pytest_asyncio

@pytest.fixture
def app():
    with ExitStack():
        yield main_app
        
@pytest.fixture
def client(app):
    with TestClient(app) as client:
        yield client
        
@pytest.fixture(scope="session")
def test_db():
    config = DBConfig(**test_database_config)
    db_handler = DatabaseHandler(config)
    yield db_handler
        
## Fixtures for test database - Use pytest_asyncio.fixture for async fixtures
@pytest_asyncio.fixture(scope="function")
async def initialize_test_database(test_db):
    await test_db.drop_all()  # Clean slate
    await test_db.create_all()
    
@pytest_asyncio.fixture(scope="function", autouse=True)
async def override_test_dependency(app, test_db: DatabaseHandler):
    app.dependency_overrides[db.session] = test_db.session
        
