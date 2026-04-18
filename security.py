from database import database, user_table
from passlib.context import CryptContext
import datetime
from jose import jwt, ExpiredSignatureError, JWTError
from fastapi import HTTPException, Depends
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer

pwd_context = CryptContext(schemes=["bcrypt"])
SECRET_KEY = "@gdururbnbddn#2435674@cbdcibcbjiwfnefnru"
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

async def get_user(email : str):
	query = user_table.select().where(user_table.c.email == email)
	result = await database.fetch_one(query)
	if result:
		return result
	
async def get_password_hash(password : str) -> str:
	return pwd_context.hash(password)

async def verify_password(plain_password : str, hashed_password : str) -> bool:
	return pwd_context.verify(plain_password, hashed_password)

async def create_access_token (email : str):
	expire=datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=30)
	jwt_data={"sub" : email, "exp" : expire}
	encoded_jwt=jwt.encode(jwt_data, key=SECRET_KEY, algorithm=ALGORITHM)
	return encoded_jwt

async def authenticate_user(email : str, password : str):
	user = await get_user(email)
	if not user:
		raise HTTPException(status_code=401, detail="User not found please register")
	if not await verify_password(password, user.password):
		raise HTTPException(status_code=401, detail="Password is incorrect")
	
	return user

async def get_current_user(token : Annotated[str, Depends(oauth2_scheme)]):
	try:
		payload = jwt.decode(token, key=SECRET_KEY, algorithms=[ALGORITHM] )
		email = payload.get("sub")
	except ExpiredSignatureError as e:
		raise HTTPException(status_code=401, detail="Token was expired") from e
	except JWTError as e:
		raise HTTPException(status_code=401, detail="Invalid JWT, please login login")
	
	user = await get_user(email=email)
	if user is None:
		raise HTTPException(status_code=401, detail="user not found")
	
	return user

	