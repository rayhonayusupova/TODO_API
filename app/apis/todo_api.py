from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import models
from app.schemes import todo_schems
from app.dependencies.db_dep import get_db

router = APIRouter(prefix="/todos", tags=["Todo API"])


@router.post("/", response_model=todo_schems.TodoOut)
def create_todo(todo: todo_schems.TodoCreate, db: Session = Depends(get_db)):
    new_todo = models.ToDo(**todo.dict())
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo


@router.get("/", response_model=list[todo_schems.TodoOut])
def get_all(db: Session = Depends(get_db)):
    return db.query(models.ToDo).all()


@router.get("/{todo_id}", response_model=todo_schems.TodoOut)
def get_one(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(models.ToDo).filter(models.ToDo.id == todo_id).first()
    if not todo:
        raise HTTPException(404, "Todo not found")
    return todo


@router.put("/{todo_id}", response_model=todo_schems.TodoOut)
def update(todo_id: int, data: todo_schems.TodoUpdate, db: Session = Depends(get_db)):
    todo = db.query(models.ToDo).filter(models.ToDo.id == todo_id).first()
    if not todo:
        raise HTTPException(404, "Todo not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(todo, key, value)

    db.commit()
    db.refresh(todo)
    return todo


@router.delete("/{todo_id}")
def delete(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(models.ToDo).filter(models.ToDo.id == todo_id).first()
    if not todo:
        raise HTTPException(404, "Todo not found")

    db.delete(todo)
    db.commit()
    return {"message": "Deleted"}
