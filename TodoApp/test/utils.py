import pytest
from fastapi.testclient import TestClient

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from ..model.todos.todos import Todos
from ..main import app


SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///./testapp.db"

engine = create_engine(
    SQLALCHEMY_TEST_DATABASE_URL, connect_args={"check_same_thread": False}
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def test_todo():
    db = TestingSessionLocal()
    todo = Todos(
        id=1,
        title="Testing the endpoint",
        description="This is a test todo item",
        priority=1,
        completed=False,
        owner_id=1,
    )
    db.add(todo)
    db.commit()
    db.refresh(todo)
    yield todo
    db.delete(todo)
    db.commit()
    db.close()

def override_get_current_user():
    return {"id": 1, "username": "testuser", "user_role": "user"}

client = TestClient(app)