from fastapi                     import APIRouter, Path, status, Depends, HTTPException
from typing                      import Annotated
from sqlalchemy.orm              import Session
from database                    import SessionLocal
from model.schemas.todos_request import TodoRequest
from model.todos                 import todos

router = APIRouter(prefix="/todos", tags=["todos"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@router.get("/")
async def read_all(db: db_dependency):
    todos = db.query(todos).all()
    return todos

@router.get("/todo/{todoId}", status_code=status.HTTP_200_OK)
async def getTodoById(db: db_dependency, todoId: int = Path(gt=0)):
    todo = db.query(todos).filter(todos.id == todoId).first()
    if todo is not None:
        return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@router.post("/todo/", status_code=status.HTTP_201_CREATED)
async def createTodo(db: db_dependency, todoRequest: TodoRequest):
    new_todo = Todos(**todoRequest.dict())
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

@router.put("/todo/{todoId}", status_code=status.HTTP_204_NO_CONTENT)
async def updateTodo(
    db: db_dependency, todoId: int = Path(gt=0), todoRequest: TodoRequest = ...
):
    todo = db.query(todos).filter(todos.id == todoId).first()
    if todo is not None:
        todo.title = todoRequest.title
        todo.description = todoRequest.description
        todo.pripority = todoRequest.pripority
        todo.completed = todoRequest.completed
        db.commit()
        db.refresh(todo)
        return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@router.delete("/todo/{todoId}", status_code=status.HTTP_204_NO_CONTENT)
async def deleteTodo(db: db_dependency, todoId: int = Path(gt=0)):
    todo = db.query(todos).filter(todos.id == todoId).first()
    if todo is not None:
        db.delete(todo)
        db.commit()
        return
    raise HTTPException(status_code=404, detail="Todo not found")
