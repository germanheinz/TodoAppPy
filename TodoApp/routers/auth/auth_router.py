from fastapi                    import APIRouter, Depends, status
from fastapi.security           import OAuth2PasswordRequestForm, OAuth2PasswordBearer

from ...database                   import SessionLocal

from sqlalchemy.orm             import Session
from typing_extensions          import Annotated

from ...model.schemas.user_request import UserRequest
from ...model.schemas.token        import Token

from ...services.auth.auth_service import register_user, login_for_access_token
from passlib.context            import CryptContext


brycpt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]


router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/")
async def create_user(user_request: UserRequest, db: db_dependency):
    user = register_user(db, user_request)
    return {"message": "User created", "user_id": user.id}


@router.post("/token", response_model=Token, status_code=status.HTTP_200_OK)
async def get_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: db_dependency):
    return login_for_access_token(db, form_data)