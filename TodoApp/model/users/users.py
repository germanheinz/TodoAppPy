from ...database import Base
from sqlalchemy import Column, Integer, String, Boolean


class Users(Base):

    __tablename__ = "users"

    id              = Column(Integer, primary_key=True, index=True)
    email           = Column(String, unique=True, index=True, nullable=False)
    username        = Column(String, unique=True, index=True, nullable=False)
    first_name      = Column(String)
    last_name       = Column(String)
    hashed_password = Column(String, nullable=False)
    is_active       = Column(Boolean, default=True)
    role            = Column(String, default="user")
    phone_number    = Column(String)