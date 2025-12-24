from fastapi import FastAPI
from database import Base, engine
from controllers.todos_controller import router as todos_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(todos_router)
    