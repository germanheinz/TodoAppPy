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


def test_create_todo(test_todo):
    request_data={
        'title': 'New Todo',
        'description': 'This is a new todo item',
        'priority': 2,
        'completed': False
    }
    resp = client.post("/todos", json=request_data)
    assert resp.status_code == 201

    db = TestingSessionLocal()
    created_todo = db.query(Todos).filter(Todos.id == 2).first()
    assert created_todo is not None
    assert created_todo.description == 'This is a new todo item'


def test_update_todo(test_todo):
    request_data={
        'title': 'Updated Todo',
        'description': 'This is an updated todo item',
        'priority': 3,
        'completed': True
    }
    resp = client.put(f"/todos/{test_todo.id}", json=request_data)
    assert resp.status_code == 204

    db = TestingSessionLocal()
    updated_todo = db.query(Todos).filter(Todos.id == test_todo.id).first()
    assert updated_todo.title == 'Updated Todo'
    assert updated_todo.description == 'This is an updated todo item'
    assert updated_todo.priority == 3
    assert updated_todo.completed is True

def test_delete_todo(test_todo):
    resp = client.delete(f"/todos/{test_todo.id}")
    assert resp.status_code == 204

    db = TestingSessionLocal()
    deleted_todo = db.query(Todos).filter(Todos.id == test_todo.id).first()
    assert deleted_todo is None