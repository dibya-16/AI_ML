#pip install passlib (password hash korte help kore)
#pip install bcrypt==4.0.1 (here 4.0.1 version install kora hoise. password hash korte help kore)
#pip install python-multipart 
#pip install "python-jose[cryptography]" (for JWT)
#openssl rand -hex 32 (random secret key generate kore. jeta jwt teh laage.eta terminal dile secret key dibe random)



from fastapi import FastAPI, APIRouter, Depends, HTTPException
from pydantic import BaseModel,Field
from sqlalchemy.orm import Session
from datetime import timedelta, datetime, timezone
from typing import Annotated
from database import SessionLocal
from models import Users
from fastapi.responses import JSONResponse
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt, JWTError
from typing import Optional

router = APIRouter()

bcrypt_context = CryptContext(schemes=['bcrypt'], deprecated='auto')
OAuth2_bearer = OAuth2PasswordBearer(tokenUrl='login')

SECRET_KEY ='ed3830cf40cb6d96bf81c7b94d558a01146ea09e7165a3d545c62c563482723b'
ALGORITHM = 'HS256' 

class CreateUsers(BaseModel):
    email : str
    username : str
    firstname : str
    lastname : str
    password : str
    role : str
    phone_number:str # add after alembic

class UpdateUser(BaseModel):
    email : Optional[str] = Field(default=None)
    username : Optional[str] = Field(default=None)
    firstname : Optional[str] = Field(default=None)
    lastname : Optional[str]= Field(default=None)
    phone_number: Optional[str]= Field(default=None)

class UpdatePassword(BaseModel):
    current_password: str
    new_password: str    



def authenticate_user(username, password, db):
    user = db.query(Users).filter(Users.username == username).first()
    if user is None:
        return False
    if bcrypt_context.verify(password, user.hash_password):
        return user
    return False

def create_access_token(username: str, user_id: int, role: str, expires_delta: timedelta):
    encode = {'sub': username, 'id': user_id,'role': role}
    expires = datetime.now(timezone.utc) + expires_delta #(datetime.now) current  login time history rakhe. r (expire_delta:timedelta) kotokhon time token tah valid thakbe sheta fix rakhe.so valid time porjonto login er por automatic log out hoye jabe.cz token expire hoye jabe.then abar login korte hobe
    encode.update({'exp': expires})
    return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)


def get_current_user(token: Annotated[str, Depends(OAuth2_bearer)]):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get('sub')
        user_id: int = payload.get('id')
        role: str = payload.get('role')
        if username is None or user_id is None:
            raise HTTPException(status_code=404, detail='User not found')
        return {'username': username, 'id': user_id, 'role': role}
    except:
        raise HTTPException(status_code=404, detail='User not found')


def get_db(): #database k open kore
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)] #database k open kore
user_dependency = Annotated[dict, Depends(get_current_user)] # token decode kore current user k niye ashe.etar format dictionary hobe

@router.post('/createuser')
def create_users(db : db_dependency, new_user : CreateUsers):
    user_model = Users( # model_dump nah kore manually all details nisi cz password save korte chai nah database ah.eta alada thakbe
        email = new_user.email,
        username = new_user.username,
        firstname = new_user.firstname,
        lastname = new_user.lastname,
        hash_password = bcrypt_context.hash(new_user.password),
        is_active = True,
        role = new_user.role,
        phone_number=new_user.phone_number # add after alembic
    )

    db.add(user_model)
    db.commit()

    return JSONResponse(status_code=201, content={'message' : 'User created successfully'})


@router.post('/login')
def login_user(db : db_dependency, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    
    user = authenticate_user(form_data.username, form_data.password, db) 
    if not user: 
        raise HTTPException(status_code=401, detail='Failed Authentication')
    
    token = create_access_token(user.username, user.id, user.role, timedelta(minutes=30))
    return {'access_token': token, 'token_type': 'bearer'}


@router.put('/edituser')
def update_user(user: user_dependency, db : db_dependency, update_user : UpdateUser):

    if user is None: 
        raise HTTPException(status_code=401, detail='Failed Authentication')

    user = db.query(Users).filter(Users.id == user.get('id')).first()
    
    
    update_data = update_user.model_dump(exclude_unset=True)

    for key,value in update_data.items():
        setattr(user,key,value) #set attribute function
    
    db.commit()
    return JSONResponse(status_code=200, content={'message' : 'User updated successfully'})


@router.put('/changepassword')
def update_password(user: user_dependency, db : db_dependency, updates_password : UpdatePassword):

    if user is None: 
        raise HTTPException(status_code=401, detail='Failed Authentication')

    user = db.query(Users).filter(Users.id == user.get('id')).first()
    if not bcrypt_context.verify(updates_password.current_password, user.hash_password):
        raise HTTPException(status_code=401, detail='Wrong Password')

    user.hash_password=bcrypt_context.hash(updates_password.new_password)

    
    
    db.add(user)
    db.commit()
    return JSONResponse(status_code=200, content={'message' : 'Password updated successfully'})


