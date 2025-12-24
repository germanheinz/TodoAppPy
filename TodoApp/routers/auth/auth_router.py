from fastapi import APIRouter

from model.schemas.user_request import UserRequest
from model.users.users import Users

router = APIRouter()

@router.post("/auth")
async def createUser(user_request: UserRequest):
    user_request = Users(
        email=user_request.email,
        first_name=user_request.first_name,
        last_name=user_request.last_name,
        username=user_request.username,
        hashed_password=user_request.password,
        role=user_request.role,
        is_active=True
    )
    return user_request