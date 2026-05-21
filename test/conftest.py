import pytest
from fastapi.testclient import TestClient
import sys
import os
from app.main import app
import app.database as database

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

@pytest.fixture
def client():
    # Тестовый клиент для FastAPI
    return TestClient(app)

@pytest.fixture
def temp_db(tmp_path):
    # Временная БД для тестов (чтобы не трогать реальную)
    original_db = database.DB_PATH
    database.DB_PATH = str(tmp_path / "test_cache.db")
    database.init_db()
    yield
    database.DB_PATH = original_db