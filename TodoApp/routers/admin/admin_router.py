from http.client import HTTPException
from fastapi                    import APIRouter, Depends, status
from fastapi.security           import OAuth2PasswordBearer

from ...database                   import SessionLocal

from sqlalchemy.orm             import Session
from typing_extensions          import Annotated

from ...model.schemas.user_request import UserRequest
from ...model.todos.todos          import Todos

from ...services.auth.auth_service  import getUserbyToken as getCurrentUserByToken
from passlib.context             import CryptContext


brycpt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(getCurrentUserByToken)]



admin_router = APIRouter(prefix="/admin", tags=["admin"])

@admin_router.get("/todos", status_code=status.HTTP_200_OK)
async def getAllTodos(user: user_dependency, db: db_dependency):
    if user is None or user.get("user_role") != "admin":
        raise HTTPException(status_code=401, detail="Unauthorized") 
    
    return db.query(Todos).all()
    