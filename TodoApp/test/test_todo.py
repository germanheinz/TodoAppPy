from ..routers.todos.todos_router import get_db
from ..services.auth.auth_service import getUserbyToken

from ..main     import app
from ..database import Base
from .utils     import *

app.dependency_overrides[get_db]         = override_get_db
app.dependency_overrides[getUserbyToken] = override_get_current_user

Base.metadata.create_all(bind=engine)

def test_read_all_authenticated(test_todo):
    resp = client.get("/todos")
    assert resp.status_code == 200
    assert resp.json() == [
        {
            "id": test_todo.id,
            "title": "Testing the endpoint",
            "description": "This is a test todo item",
            "priority": 1,
            "completed": False,
            "owner_id": 1,
        }
    ]

def test_read_one_authenticated(test_todo):
    resp = client.get(f"/todos/{test_todo.id}")
    assert resp.status_code == 200
    assert resp.json() == {
        "id": test_todo.id,
        "title": "Testing the endpoint",
        "description": "This is a test todo item",
        "priority": 1,
        "completed": False,
        "owner_id": 1,
    }

def test_read_one_authenticated_not_found():
    resp = client.get("/todos/todo/999")
    assert resp.status_code == 404
    assert resp.json() == {"detail": "Not Found"}