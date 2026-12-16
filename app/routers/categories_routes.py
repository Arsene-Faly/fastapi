from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Category
from app.schemas import CategoryCreate, CategoryUpdate, CategoryOut

# Déclaration des routes
router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)

# GET : récupérer toutes les catégories
@router.get("/", response_model=list[CategoryOut])
def get_categories(db: Session = Depends(get_db)):
    return db.query(Category).all()


# GET : récupérer une catégorie par son ID
@router.get("/{category_id}", response_model=CategoryOut)
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = db.get(Category, category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Catégorie introuvable"
        )

    return category


# POST : ajouter une catégorie
@router.post("/", response_model=CategoryOut, status_code=201)
def add_category(data: CategoryCreate, db: Session = Depends(get_db)):
    category = Category(name=data.name)

    db.add(category)
    db.commit()
    db.refresh(category)

    return category


# PATCH : modifier une catégorie
@router.patch("/{category_id}", response_model=CategoryOut)
def update_category(
    category_id: int,
    data: CategoryUpdate,
    db: Session = Depends(get_db)
):
    category = db.get(Category, category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Catégorie introuvable"
        )

    if data.name is not None:
        category.name = data.name

    db.commit()
    db.refresh(category)

    return category


# DELETE : supprimer une catégorie
@router.delete("/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    category = db.get(Category, category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Catégorie introuvable"
        )

    db.delete(category)
    db.commit()

    return {"message": "Catégorie supprimée"}