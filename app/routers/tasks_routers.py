
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Task, Category
from app.schemas import TaskCreate, TaskUpdate, TaskOut

# Déclaration des routes
router = APIRouter(prefix="/tasks", tags=["Tasks"])


# GET : voir toutes les tâches
@router.get("/", response_model=list[TaskOut])
def get_tasks(db: Session = Depends(get_db)):
    return db.query(Task).all()


# POST : ajouter une tâche
@router.post("/", response_model=TaskOut, status_code=201)
def add_task(data: TaskCreate, db: Session = Depends(get_db)):

    # Vérifier si la catégorie existe
    if data.category_id is not None:
        category = db.get(Category, data.category_id)

        if category is None:
            raise HTTPException(
                status_code=404,
                detail="Catégorie introuvable"
            )

    task = Task(
        title=data.title,
        category_id=data.category_id
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task


# PATCH : modifier une tâche
@router.patch("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int,
    data: TaskUpdate,
    db: Session = Depends(get_db)
):
    task = db.get(Task, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Tâche introuvable"
        )

    if data.title is not None:
        task.title = data.title

    if data.done is not None:
        task.done = data.done

    # Modifier la catégorie
    if data.category_id is not None:
        category = db.get(Category, data.category_id)

        if category is None:
            raise HTTPException(
                status_code=404,
                detail="Catégorie introuvable"
            )

        task.category_id = data.category_id

    db.commit()
    db.refresh(task)

    return task


# DELETE : supprimer une tâche
@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):

    task = db.get(Task, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Tâche introuvable"
        )

    db.delete(task)
    db.commit()

    return {"message": "Tâche supprimée"}
