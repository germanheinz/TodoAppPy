from fastapi import FastAPI
from .database import Base, engine

from .routers.auth.auth_router   import router as auth_router
from .routers.todos.todos_router import router as todos_router
from .routers.admin.admin_router import admin_router as admin_router

from .routers.users.users_router import user_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(todos_router)
app.include_router(auth_router)
app.include_router(admin_router)
app.include_router(user_router)
