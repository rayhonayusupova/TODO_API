from sqlalchemy import String,Integer,ForeignKey,DateTime
from app.db.base import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from datetime import datetime,timezone

class User(Base):
    __tablename__="users"
    id:Mapped[int]=mapped_column(primary_key=True)
    username:Mapped[str]=mapped_column(unique=True)
    password:Mapped[str]=mapped_column()
    todos:Mapped["ToDo"]=relationship(back_populates="user")

class ToDo(Base):
    __tablename__="todos"
    id:Mapped[int]=mapped_column(primary_key=True)
    title:Mapped[str]=mapped_column(String(200))
    completed:Mapped[bool]=mapped_column(default=False)
    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        default=datetime.now(timezone.utc)
        )
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id"))
    user:Mapped["User"]=relationship(back_populates="todos")
    
