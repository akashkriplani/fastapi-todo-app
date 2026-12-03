from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated
from sqlalchemy.orm import Session
from ..models import Users
from ..database import SessionLocal
from starlette import status
from .auth import get_current_user
from passlib.context import CryptContext
from pydantic import BaseModel, Field

router = APIRouter(
    prefix='/user',
    tags=['user']
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
bcryptContext = CryptContext(schemes=["bcrypt"], deprecated="auto")
        
db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

class UserVerification(BaseModel):
    password: str
    new_password: str = Field(min_length=6)

# this endpoint should return all information about the user that is currently logged in.
@router.get("/", status_code=status.HTTP_200_OK)
async def get_user(user: user_dependency, db: db_dependency):
    if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail='Authentication failed.'
            )
    user_data = db.query(Users).filter(Users.username == user.get('username')).first()
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='User not found.'
        )
    return user_data

#  this endpoint should allow a user to change their current password.
@router.put('/password', status_code=status.HTTP_204_NO_CONTENT)
async def change_password(user: user_dependency, db: db_dependency, user_verification: UserVerification):
    if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail='Authentication failed.'
            )
            
    user_model = db.query(Users).filter(Users.id == user.get('id')).first()
    
    if not user_model or not bcryptContext.verify(user_verification.password, user_model.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Error on password change.'
        )

    if bcryptContext.verify(user_verification.new_password, user_model.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='New password cannot be the same as the current password.'
        )
    
    user_model.hashed_password = bcryptContext.hash(user_verification.new_password)
    
    db.add(user_model)
    db.commit()
    
@router.put("/phone-number/{phone_number}", status_code=status.HTTP_204_NO_CONTENT)
async def change_phone_number(user: user_dependency, db: db_dependency, phone_number: str):
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Authentication failed.'
        )
    user_model = db.query(Users).filter(Users.id == user.get('id')).first()
    user_model.phone_number = phone_number
    db.add(user_model)
    db.commit()