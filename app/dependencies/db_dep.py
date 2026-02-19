from app.db.base import SessionLocal
from sqlalchemy.orm import Session
from fastapi import Depends
from typing import Annotated

def get_db():
   session=SessionLocal() 
   try:
      yield session
   finally:
      session.close()


DbDep=Annotated[Session,Depends(get_db)]