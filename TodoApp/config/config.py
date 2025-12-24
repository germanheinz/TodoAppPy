from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer

SECRET_KEY = "35dd7ddb19cb48af205c9de14df9511c9e8ffddbb9a6c6baef6df48280ac3b79"
ALGORITHM = "HS256"

brycpt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")
