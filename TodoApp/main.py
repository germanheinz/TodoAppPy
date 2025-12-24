from fastapi  import FastAPI
from database import Base, engine

from routers.auth.auth_router   import router as auth_router
from routers.todos.todos_router import router as todos_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(todos_router)
app.include_router(auth_router)
    