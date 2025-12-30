from fastapi           import Depends, status
from fastapi.security  import OAuth2PasswordBearer

from ...model.schemas.user_request import UserRequest
from ...repositories.auth_repository import create_user

from datetime           import timedelta, datetime

from fastapi import HTTPException, status

from sqlalchemy.orm    import Session
from typing_extensions import Annotated

from ...model.users.users import Users

from passlib.context   import CryptContext
from jose              import JWTError, jwt

from ...config.config     import SECRET_KEY, ALGORITHM

brycpt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")

def login_for_access_token(db: Session, form_data):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='could not validate User')
    token = create_access_token(
        username=user.username,
        user_id=user.id,
        user_role=user.role,
        expires_delta=timedelta(minutes=30)
    )
    return {"access_token": token, "token_type": "bearer"}


def register_user(db: Session, user_request: UserRequest):
    user_data = user_request.model_dump()
    user_data["hashed_password"] = brycpt_context.hash(user_data.pop("password"))
    user = create_user(db, user_data)
    return user

def authenticate_user(db: Session, username: str, password: str):
    user = db.query(Users).filter(Users.username == username).first()
    if not user:
        return False
    if not brycpt_context.verify(password, user.hashed_password):
        return False
    return user



def create_access_token(username: str, user_id: int, user_role: str, expires_delta: timedelta):
    encode = {"sub": username, "id": user_id, "role": user_role}
    expires = datetime.utcnow() + expires_delta
    encode.update({"exp": expires})
    return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)


def getUserbyToken(token: Annotated[str, Depends(oauth2_bearer)]):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        username: str  = payload.get("sub")
        user_id: int   = payload.get("id")
        user_role: str = payload.get("role")

        if username is None or user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="could not validate User",
            )

        return {"username": username, "id": user_id, "user_role": user_role}

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="could not validate User"
        )
