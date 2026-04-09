from fastapi import APIRouter, HTTPException, Path, Query, Depends
from sqlmodel import Session, select
from typing import List
from app.schemas.todo import TodoCreate, TodoResponse
from app.models.todo import Todo
from app.database import get_session

router = APIRouter(prefix="/todos", tags=["Todos"])

@router.post("", response_model=TodoResponse)
def create_todo(*, session: Session = Depends(get_session), todo: TodoCreate):
    db_todo = Todo(title=todo.title, description=todo.description)
    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return db_todo

@router.get("", response_model=List[TodoResponse])
def get_todos(
    skip: int = Query(0, description="Number of items to skip"),
    limit: int = Query(10, description="Max number of items to return"),
    session: Session = Depends(get_session)
):
    todos = session.exec(select(Todo).offset(skip).limit(limit)).all()
    return todos

@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(
    *, 
    session: Session = Depends(get_session), 
    todo_id: int = Path(...)
):
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@router.put("/{todo_id}/complete", response_model=TodoResponse)
def complete_todo(
    *, 
    session: Session = Depends(get_session), 
    todo_id: int = Path(...)
):
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    todo.completed = True
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo
