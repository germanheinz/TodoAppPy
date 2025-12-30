from fastapi                     import APIRouter, Path, status, Depends, HTTPException
from typing                      import Annotated
from pydantic import BaseModel
from sqlalchemy.orm              import Session
from ...database                    import SessionLocal
from ...services.auth.auth_service  import getUserbyToken  
from ...model.users.users           import Users
from passlib.context   import CryptContext

class UserVerification(BaseModel):
    old_password: str
    new_password: str

brycpt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
user_router = APIRouter(prefix="/users", tags=["users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(getUserbyToken)]

@user_router.get("/get_user")
async def get_user(user: user_dependency, db: db_dependency):
    if(user is None):
          raise HTTPException(status_code=401, detail="Unauthorized")
       

    return db.query(Users).filter(Users.id == user["id"]).first()


@user_router.put("/password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(user: user_dependency, db: db_dependency, user_verification: UserVerification):
   

    if(user is None):
        raise HTTPException(status_code=401, detail="Unauthorized")

    user_model = db.query(Users).filter(Users.id == user["id"]).first()

    if not brycpt_context.verify(user_verification.old_password, user_model.hashed_password):
        raise HTTPException(status_code=400, detail="Old password is incorrect")
    user_model.hashed_password = brycpt_context.hash(user_verification.new_password)
    
    db.add(user_model)
    db.commit()

