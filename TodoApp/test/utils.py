import pytest
from fastapi.testclient import TestClient

from sqlalchemy import create_engine, text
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
  
    todo = Todos(
        title="Testing the endpoint",
        description="This is a test todo item",
        priority=1,
        completed=False,
        owner_id=1,
    )
    db = TestingSessionLocal()
    db.add(todo)
    db.commit()
    yield todo
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM todos;"))
        connection.commit()

def override_get_current_user():
    return {"id": 1, "username": "testuser", "user_role": "user"}

client = TestClient(app)