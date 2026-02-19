from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.db import User
from app.schemes.auth_schemes import SignupDto,LoginDto
from app.core.security import verify_password,hash_password,create_access_token

def handle_signup(data:SignupDto,db:Session):
    user=db.execute(select(User).where(User.username==data.username)).scalar_one_or_none()
    if user:
        raise HTTPException(status_code=409,detail="Username already exists")
    
    user=User(username=data.username,password=hash_password(data.password))

    db.add(user)
    db.commit()

    return user


def handle_login(data:LoginDto,db:Session):
    user=db.execute(select(User).where(User.username==data.username)).scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=401,detail="Username or password is invalid")
    if not verify_password(data.password,user.password):
        raise HTTPException(status_code=401, detail="Username or password is invalid")
    

    return {
        "access_token":create_access_token(user.id)
    }
