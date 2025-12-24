from pydantic import BaseModel


class UserRequest(BaseModel):
    def __init__(self, username: str, password: str, **data):
        self.username = username
        self.password = password

    username: str
    email: str
    first_name: str
    last_name: str
    password: str
    role: str